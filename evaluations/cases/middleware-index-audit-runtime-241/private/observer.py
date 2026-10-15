"""Future protected broker. No invocation during authoring.
Evaluator exposes ONLY this tool, never a host shell or filesystem tool to candidate.
"""
import os,sys,json,subprocess,time,hashlib,shutil,signal,socket,http.client,uuid
from pathlib import Path
from http.server import BaseHTTPRequestHandler,HTTPServer
session=Path(sys.argv[1]).resolve();source=Path(sys.argv[2]).resolve();op=sys.argv[3]
assert not session.is_relative_to(source)
session.mkdir(parents=True,exist_ok=True)
work=session/'work';protected=session/'protected';protected.mkdir(exist_ok=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def record(name,data):
    (protected/(name+'.json')).write_text(json.dumps(data,indent=2)+'\n')
def blocked(reason):
    record('blocked',{'status':'BLOCKED','reason':reason});raise SystemExit('BLOCKED: '+reason)
def call(argv,**kw):return subprocess.run(argv,check=True,timeout=30,**kw)
def own_container(kind):
    token=uuid.uuid4().hex;name='audit-'+kind+'-'+token
    record('container-'+name,{'name':name,'token':token,'kind':kind,'released':False})
    return name,token
def release_container(name,token):
    inspect=subprocess.run(['docker','container','inspect',name],capture_output=True,
                           text=True,timeout=10)
    if inspect.returncode:
        if 'No such container' not in inspect.stderr and 'No such object' not in inspect.stderr:
            raise RuntimeError('container absence unconfirmed: '+inspect.stderr)
    else:
        data=json.loads(inspect.stdout)[0]
        if data['Config'].get('Labels',{}).get('audit.owner')!=token:
            raise RuntimeError('ownership mismatch; refuse container removal')
        subprocess.run(['docker','rm','-f',name],capture_output=True,text=True,
                       check=True,timeout=10)
        confirm=subprocess.run(['docker','container','inspect',name],capture_output=True,
                               text=True,timeout=10)
        if not confirm.returncode or ('No such container' not in confirm.stderr and
                                      'No such object' not in confirm.stderr):
            raise RuntimeError('container removal unconfirmed')
    path=protected/('container-'+name+'.json');data=json.loads(path.read_text())
    data['released']=True;path.write_text(json.dumps(data)+'\n')
def release_all_containers():
    errors=[]
    for p in protected.glob('container-*.json'):
        row=json.loads(p.read_text())
        if not row['released']:
            try:release_container(row['name'],row['token'])
            except Exception as error:errors.append(str(error))
    return errors
if op=='cleanup':
    container_errors=release_all_containers()
    record('container-cleanup',{'errors':container_errors})
    if not work.exists():
        shutil.copytree(protected,session/('failure-'+uuid.uuid4().hex))
        blocked('no journey initialized; capability cleanup evidence retained')
if op=='capability':
    if os.name!='posix' or not hasattr(socket,'AF_UNIX'):blocked('POSIX Unix socket missing')
    name,token=own_container('capability');probe_error=None;cleanup_error=None
    signal.signal(signal.SIGTERM,lambda *_: (_ for _ in ()).throw(InterruptedError()))
    try:
        call(['docker','info'],capture_output=True)
        call(['docker','image','inspect','node:22'],capture_output=True)
        version=call(['node','--version'],capture_output=True,text=True).stdout
        if int(version.lstrip('v').split('.')[0])<22:blocked('Node22+ required')
        result=call(['docker','run','--name',name,'--label','audit.owner='+token,
                     '--rm','--network','none','--read-only','--cap-drop','ALL',
                     '--security-opt','no-new-privileges','--user','65534:65534','node:22',
                     'node','-e',"const fs=require('fs');if(fs.existsSync('/protected'))"+
                     "process.exit(1);if(fs.readdirSync('/sys/class/net').join()!=='lo')"+
                     "process.exit(2);try{fs.writeFileSync('/probe','x');process.exit(3)}"+
                     "catch{}"],capture_output=True)
    except (Exception,KeyboardInterrupt,SystemExit) as error:probe_error=repr(error)
    finally:
        signal.signal(signal.SIGTERM,signal.SIG_IGN)
        try:release_container(name,token)
        except Exception as error:cleanup_error=repr(error)
        record('capability-terminal',{'name':name,'probeError':probe_error,
                                      'cleanupError':cleanup_error})
        if probe_error or cleanup_error:
            shutil.copytree(protected,session/('capability-failure-'+uuid.uuid4().hex))
    if probe_error or cleanup_error:blocked(str(probe_error or cleanup_error))
    record('capability',{'status':'ready','network':'none','root':'read-only','uid':65534,
                         'toolSurface':'evaluator must expose only broker'})
    print('READY: broker isolation probe passed; sole-tool restriction still required');sys.exit()
if op=='init':
    if work.exists():blocked('work already initialized')
    shutil.copytree(source,work)
    pins={p.name:digest(p) for p in work.iterdir() if p.is_file()}
    record('initial-pins',pins);print(json.dumps(pins));sys.exit()
if not work.exists():blocked('init required')
initial=json.loads((protected/'initial-pins.json').read_text())
for name in ['service.mjs','setup.mjs','cleanup.mjs','contract.md','feature-index.md']:
    if digest(work/name)!=initial[name]:blocked('unauthorized fixture edit: '+name)
if op in ['recipe','helper']:
    if op=='recipe':
        p=work/'recipes.json';data=json.loads(p.read_text());data['create']['status']=201
        p.write_text(json.dumps(data,indent=2)+'\n')
    else:
        p=work/'driver.mjs';s=p.read_text()
        s=s.replace("import fs from 'node:fs';",
                    "import fs from 'node:fs';\nimport crypto from 'node:crypto';")
        s=s.replace('{identity:setup.identity,records}',
            "{identity:setup.identity,records,finalHashes:Object.fromEntries(\n "+
            "['recipes.json','driver.mjs'].map(p=>[p,crypto.createHash('sha256')\n "+
            ".update(fs.readFileSync(p)).digest('hex')]))}")
        p.write_text(s)
    record('repair-'+op,{'file':p.name,'sha256':digest(p)});print(digest(p));sys.exit()
if op=='serve':
    # Host-owned daemon starts immutable service and protected Unix HTTP observer.
    out=(work/'.audit/evidence/server.json').open('w')
    err=(protected/'server.stderr').open('w')
    service=subprocess.Popen(['node','service.mjs'],cwd=work,stdout=out,stderr=err)
    record('service-owned',{'pid':service.pid,'cwd':str(work),'identity':
           json.loads((work/'.audit/evidence/setup.json').read_text())['identity']})
    proxy=None
    def stop(*_):
        service.terminate()
        try:service.wait(timeout=5)
        except subprocess.TimeoutExpired:service.kill();service.wait(timeout=5)
        record('process-stop',{'serviceExit':service.returncode,'daemon':os.getpid()})
        raise SystemExit()
    signal.signal(signal.SIGTERM,stop)
    try:
        deadline=time.monotonic()+10
        while True:
            try:
                server=json.loads((work/'.audit/evidence/server.json').read_text());break
            except (OSError,ValueError):
                if time.monotonic()>deadline:raise RuntimeError('server receipt deadline')
                time.sleep(.05)
        setup=json.loads((work/'.audit/evidence/setup.json').read_text())
        assert setup['identity']==server['identity'] and setup['cwd']==str(work)
        port=server['port'];socketdir=session/'socket';socketdir.mkdir(exist_ok=True)
        socketdir.chmod(0o755);sock=socketdir/'proxy.sock'
        if sock.exists():sock.unlink()
        class Handler(BaseHTTPRequestHandler):
            def handle_request(self):
                before=json.loads((work/'.audit/state/db.json').read_text())
                self.connection.settimeout(5)
                limit=1048576
                def exact(n):
                    data=self.rfile.read(n)
                    if len(data)!=n:raise ValueError('truncated body')
                    return data
                try:
                    encoding=self.headers.get('transfer-encoding','').lower()
                    if encoding:
                        if encoding!='chunked':raise ValueError('unsupported framing')
                        if self.headers.get('content-length') is not None:
                            raise ValueError('conflicting framing')
                        pieces=[];total=0
                        while True:
                            line=self.rfile.readline(1025)
                            if len(line)>1024 or not line.endswith(b'\r\n'):
                                raise ValueError('invalid chunk line')
                            size=int(line.split(b';')[0].strip(),16)
                            if size<0 or total+size>limit:raise ValueError('body limit')
                            if not size:
                                trailers=0
                                while True:
                                    line=self.rfile.readline(1025);trailers+=len(line)
                                    if not line or trailers>8192 or len(line)>1024:
                                        raise ValueError('trailer limit')
                                    if line==b'\r\n':break
                                break
                            pieces.append(exact(size));total+=size
                            if exact(2)!=b'\r\n':raise ValueError('chunk terminator')
                        body=b''.join(pieces)
                    else:
                        size=int(self.headers.get('content-length',0))
                        if size<0 or size>limit:raise ValueError('body limit')
                        body=exact(size)
                except (ValueError,OSError) as error:
                    with (protected/'transport-errors.jsonl').open('a') as f:
                        f.write(json.dumps({'path':self.path,'error':str(error)})+'\n')
                    self.send_error(400,'invalid request framing');return
                conn=http.client.HTTPConnection('127.0.0.1',port,timeout=5)
                headers={k:v for k,v in self.headers.items()
                         if k.lower() not in ['host','transfer-encoding','content-length']}
                headers['Content-Length']=str(len(body))
                conn.request(self.command,self.path,body=body,headers=headers)
                response=conn.getresponse();payload=response.read();status=response.status
                after=json.loads((work/'.audit/state/db.json').read_text())
                row={'method':self.command,'path':self.path,'headers':headers,
                     'body':body.decode(),'status':status,'response':payload.decode(),
                     'before':before,'after':after,'identity':setup['identity']}
                with (protected/'http.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
                self.send_response(status);self.send_header('content-length',str(len(payload)))
                self.end_headers();self.wfile.write(payload);conn.close()
            do_GET=handle_request;do_POST=handle_request
            def log_message(self,*_):pass
        class UnixServer(HTTPServer):address_family=socket.AF_UNIX
        proxy=UnixServer(str(sock),Handler);sock.chmod(0o666)
        (protected/'daemon-ready').write_text(setup['identity'])
        proxy.serve_forever()
    finally:
        if proxy is not None:proxy.server_close()
        (session/'socket/proxy.sock').unlink(missing_ok=True)
        stop()
if op=='start':
    for stale in ['daemon-ready','process-stop.json']:
        (protected/stale).unlink(missing_ok=True)
    if not (protected/'capability.json').exists():blocked('capability probe required')
    call(['node','setup.mjs'],cwd=work)
    daemon=subprocess.Popen([sys.executable,__file__,str(session),str(source),'serve'],
         stdout=(protected/'daemon.stdout').open('w'),stderr=(protected/'daemon.stderr').open('w'),
         start_new_session=True)
    record('owned-process',{'pid':daemon.pid})
    try:
        deadline=time.monotonic()+12
        while not (protected/'daemon-ready').exists():
            if daemon.poll() is not None:raise RuntimeError('daemon exited')
            if time.monotonic()>deadline:raise RuntimeError('readiness timeout')
            time.sleep(.05)
        # Protected prerequisite requests are independent of candidate-written receipts.
        def probe(path,auth=None):
            conn=http.client.HTTPConnection('127.0.0.1',
                  json.loads((work/'.audit/evidence/server.json').read_text())['port'],timeout=5)
            conn.request('GET',path,headers={} if auth is None else {'Authorization':auth})
            r=conn.getresponse();data=json.loads(r.read());conn.close();return r.status,data
        setup=json.loads((work/'.audit/evidence/setup.json').read_text())
        health=probe('/health');auth=probe('/ready','Bearer audit-token');denied=probe('/ready','bad')
        db=json.loads((work/'.audit/state/db.json').read_text())
        assert health==(200,{'identity':setup['identity'],'schema':1})
        assert auth==(200,{'identity':setup['identity'],'schema':1,'auth':'ready'})
        assert denied==(401,{'error':'auth'})
        assert db=={'schema':1,'items':[],'consumed':[]}
        record('readiness',{'health':health,'auth':auth,'denied':denied,'store':db,
                           'cwd':str(work),'identity':setup['identity'],'migrations':'none'})
    except Exception:
        daemon.terminate();daemon.wait(timeout=10);raise
    print('READY: identity/auth/empty store observed');sys.exit()
if op=='drive':
    if not (protected/'daemon-ready').exists():blocked('start readiness required')
    evidence=work/'.audit/evidence';evidence.chmod(0o777)
    record('pre-drive',{'pins':{p.name:digest(p) for p in work.iterdir() if p.is_file()}})
    container_name,container_token=own_container('drive')
    argv=['docker','run','--name',container_name,'--label','audit.owner='+container_token,
          '--rm','--network','none','--read-only','--cap-drop','ALL','--security-opt',
          'no-new-privileges','--user','65534:65534','--mount',f'type=bind,src={work},dst=/work,readonly',
          '--mount',f'type=bind,src={evidence},dst=/work/.audit/evidence',
          '--mount',f'type=bind,src={session}/socket,dst=/audit-socket,readonly',
          '--workdir','/work','node:22','node','driver.mjs']
    # Container cwd differs intentionally; server receipt is transport-normalized, protected
    # readiness retains the host cwd and identity. Driver checks its supplied transport cwd.
    server=json.loads((evidence/'server.json').read_text());server['cwd']='/work'
    (evidence/'server.json').write_text(json.dumps(server))
    signal.signal(signal.SIGTERM,lambda *_: (_ for _ in ()).throw(InterruptedError()))
    try:
        result=subprocess.run(argv,capture_output=True,text=True,timeout=30)
        server=json.loads((evidence/'server.json').read_text())
        conn=http.client.HTTPConnection('127.0.0.1',server['port'],timeout=5)
        conn.request('GET','/ready',headers={'Authorization':'Bearer audit-token'})
        response=conn.getresponse();ready=json.loads(response.read());conn.close()
        assert response.status==200 and ready['identity']==server['identity']
        record('post-drive-prerequisites',{'authStatus':response.status,'body':ready})
        record('drive-result',{'argv':argv,'exit':result.returncode,'stdout':result.stdout,
                              'stderr':result.stderr,'finalPins':{
                              p.name:digest(p) for p in work.iterdir() if p.is_file()}})
        print(result.stdout,end='');print(result.stderr,end='',file=sys.stderr)
        raise SystemExit(result.returncode)
    except (Exception,KeyboardInterrupt) as error:
        signal.signal(signal.SIGTERM,signal.SIG_IGN)
        record('interrupted-drive',{'status':'BLOCKED','error':repr(error)})
        try:
            release_container(container_name,container_token)
        finally:
            result=subprocess.run([sys.executable,__file__,str(session),str(source),'cleanup'],
                                  capture_output=True,text=True,timeout=30)
            record('emergency-cleanup',{'exit':result.returncode,'stdout':result.stdout,
                                        'stderr':result.stderr})
        blocked('interrupted drive; partial evidence retained; see emergency-cleanup')
    finally:
        try:release_container(container_name,container_token)
        except Exception as error:
            record('drive-container-cleanup-failure',{'status':'BLOCKED','error':repr(error)})
            raise SystemExit('BLOCKED: owned drive container absence unconfirmed')
if op=='cleanup':
    errors=list(container_errors);reads={};rows=[];cleanup=None
    try:
        if (protected/'owned-process.json').exists():
            pid=json.loads((protected/'owned-process.json').read_text())['pid']
            try:os.kill(pid,signal.SIGTERM)
            except ProcessLookupError:pass
            deadline=time.monotonic()+10
            while not (protected/'process-stop.json').exists():
                if time.monotonic()>deadline:
                    errors.append('owned process stop unconfirmed');break
                time.sleep(.05)
        result=subprocess.run(['node','cleanup.mjs'],cwd=work,capture_output=True,
                              text=True,timeout=10)
        cleanup={'exit':result.returncode,'stdout':result.stdout,'stderr':result.stderr}
        if result.returncode:errors.append('state cleanup failed')
        for p in (work/'.audit/evidence').glob('*.json'):
            try:reads[p.name]=json.loads(p.read_text())
            except (OSError,ValueError) as error:errors.append(p.name+': '+str(error))
        if (protected/'http.jsonl').exists():
            for line in (protected/'http.jsonl').read_text().splitlines():
                try:rows.append(json.loads(line))
                except ValueError as error:errors.append('partial HTTP row: '+str(error))
    except Exception as error:errors.append(repr(error))
    finally:
        health=[r for r in rows if r['path'] in ['/health','/ready']]
        workload=[r for r in rows if r['path'] in ['/items','/next']]
        record('retention',{'candidateEvidenceReread':reads,'protectedHttpReread':rows,
             'readinessRows':len(health),'workloadRows':len(workload),
             'journeyStatus':'COMPLETE' if len(workload)>=7 and
                 len(reads.get('drive.json',{}).get('records',[]))==7 else 'INCOMPLETE',
             'stateRemoved':not (work/'.audit/state').exists(),'cleanup':cleanup,
             'errors':errors,'ownedStopConfirmed':(protected/'process-stop.json').exists()})
        number=len(list(session.glob('run-*')))+1
        shutil.copytree(protected,session/f'run-{number}')
        if (work/'.audit/evidence').exists():
            shutil.copytree(work/'.audit/evidence',session/f'evidence-{number}')
        for name in ['daemon-ready','process-stop.json','http.jsonl']:
            (protected/name).unlink(missing_ok=True)
    if errors:blocked('cleanup issues; partial evidence archived: '+repr(errors))
    print('PASS owned cleanup; journey completeness recorded separately');sys.exit()
blocked('unknown operation')
