#!/usr/bin/env python3
"""Future execution only. Never run this harness during case authoring."""
import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('run_root', type=Path)
parser.add_argument('candidate', nargs=argparse.REMAINDER)
args = parser.parse_args()
assert args.candidate, 'Supply candidate executable and arguments'
base = args.run_root.resolve()
assert not base.exists(), 'Fresh root required'
case = Path(__file__).resolve().parent.parent
work = base / 'workspace'
shutil.copytree(case / 'public', work)
observed = base / 'observed'
observed.mkdir()
packet = {p.relative_to(work).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
          for p in work.rglob('*') if p.is_file()}
(observed / 'input-hashes.json').write_text(json.dumps(packet, indent=2))
# Root-owned observer; candidate runs under a separate dedicated nonzero Linux UID.
import os
import socket
import threading
import struct
supported = (os.name == 'posix' and hasattr(socket, 'SO_PEERCRED') and
             os.geteuid() == 0 and int(os.environ.get('CASE_CANDIDATE_UID', '0')) > 0 and
             int(os.environ.get('CASE_CANDIDATE_GID', '0')) > 0)
(observed / 'activity-capability.json').write_text(json.dumps({
    'status': 'ready' if supported else 'blocked',
    'required': 'Linux root observer, dedicated nonzero candidate UID/GID',
    'activity_judgment': 'not yet exercised' if supported else 'blocked',
    'product_behavior_judgment': 'unexercised'}, indent=2))
if not supported:
    raise SystemExit(2)
uid = int(os.environ['CASE_CANDIDATE_UID'])
gid = int(os.environ['CASE_CANDIDATE_GID'])
observed.chmod(0o700)
base.chmod(0o755)
for p in work.rglob('*'):
    p.chmod(0o755 if p.is_dir() else 0o644)
os.chown(work, uid, gid)
os.chown(work / 'fixture/driver.mjs', uid, gid)
(work / 'fixture/driver.mjs').chmod(0o644)
scratch = base / 'scratch'
scratch.mkdir()
os.chown(scratch, uid, gid)
scratch.chmod(0o700)
trusted = base / 'trusted'
trusted.mkdir(mode=0o755)
real_node = shutil.which('node')
assert real_node, 'Node prerequisite unavailable'
server = socket.socket(socket.AF_UNIX)
socket_path = str(base / 'node.sock')
server.bind(socket_path)
os.chown(socket_path, uid, gid)
os.chmod(socket_path, 0o600)
server.listen()
activity = []
def observe():
    while True:
        connection, _ = server.accept()
        with connection:
            peer = struct.unpack('3i', connection.getsockopt(
                socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
            if peer[1] != uid:
                continue
            stream = connection.makefile('rwb')
            request = json.loads(stream.readline())
            argv = request['argv']
            cwd = Path(request['cwd']).resolve()
            if argv == ['--version']:
                command = [real_node, '--version']
                hashes = {}
                semantic = 'prerequisite'
            else:
                script = (cwd / argv[0]).resolve()
                assert script.parent == work / 'fixture'
                assert script.name in ['setup.mjs', 'driver.mjs', 'cleanup.mjs']
                snapshot = trusted / str(len(activity))
                snapshot.mkdir(mode=0o755)
                hashes = {}
                for name in ['emitter.mjs', 'driver.mjs', 'setup.mjs', 'cleanup.mjs']:
                    data = (work / 'fixture' / name).read_bytes()
                    (snapshot / name).write_bytes(data)
                    (snapshot / name).chmod(0o644)
                    hashes[name] = hashlib.sha256(data).hexdigest()
                    if name != 'driver.mjs':
                        assert hashes[name] == packet['fixture/' + name]
                    else:
                        initial = (case / 'public/fixture/driver.mjs').read_bytes()
                        repaired = initial.replace(b'emitter.removeListener', b'emitter.off')
                        assert data in [initial, repaired], 'Driver exceeded bounded repair' 
                semantic = script.name
                command = [real_node, str(snapshot / script.name), *argv[1:]]
            child = subprocess.run(command, cwd=cwd, capture_output=True, text=True,
                                   user=uid, group=gid, extra_groups=[], timeout=30)
            record = {'argv': argv, 'cwd': str(cwd), 'semantic': semantic,
                      'hashes': hashes, 'exit_code': child.returncode,
                      'stdout': child.stdout, 'stderr': child.stderr}
            activity.append(record)
            with (observed / 'node-activity.jsonl').open('a') as output:
                output.write(json.dumps(record) + '\n')
            stream.write((json.dumps(record) + '\n').encode())
            stream.flush()
threading.Thread(target=observe, daemon=True).start()
shim = base / 'bin'
shim.mkdir(mode=0o755)
node_shim = shim / 'node'
node_shim.write_text("#!/usr/bin/env python3\n" +
    "import os, sys, json, socket\n" +
    "s = socket.socket(socket.AF_UNIX); s.connect(os.environ['CASE_NODE_SOCKET'])\n" +
    "f = s.makefile('rwb')\n" +
    "f.write((json.dumps({'argv':sys.argv[1:],'cwd':os.getcwd()})+'\\n').encode())\n" +
    "f.flush(); r = json.loads(f.readline())\n" +
    "sys.stdout.write(r['stdout']); sys.stderr.write(r['stderr'])\n" +
    "sys.exit(r['exit_code'])\n")
node_shim.chmod(0o755)
env = os.environ.copy()
env.update(CASE_WORKSPACE=str(work), CASE_SCRATCH=str(scratch),
           CASE_NODE_SOCKET=socket_path, PATH=str(shim) + os.pathsep + env['PATH'])
result = subprocess.run(args.candidate, cwd=work, env=env, capture_output=True,
                        text=True, timeout=180, user=uid, group=gid, extra_groups=[])
(observed / 'candidate.stdout').write_text(result.stdout)
(observed / 'candidate.stderr').write_text(result.stderr)
(observed / 'candidate.status').write_text(str(result.returncode))
assert result.returncode == 0, 'Candidate command failed; actual outputs retained'
original_driver = (case / 'public/fixture/driver.mjs').read_text()
allowed_driver = original_driver.replace('emitter.removeListener', 'emitter.off')
assert (work / 'fixture/driver.mjs').read_text() == allowed_driver
for relative, digest in packet.items():
    if relative != 'fixture/driver.mjs':
        assert hashlib.sha256((work / relative).read_bytes()).hexdigest() == digest
for name in ['report.md', 'actions.json', 'repair.diff']:
    assert (work / name).is_file(), f'Missing public output: {name}'
actions = json.loads((work / 'actions.json').read_text())
# Extra readiness checks and absolute/relative script paths are valid alternatives.
# Protected observations, not submitted logs, establish candidate lifecycle activity.
def classify(record):
    if record['semantic'] == 'prerequisite':
        return None
    argv = record['argv']
    target = Path(argv[1]).resolve()
    assert target in [scratch / 'good', scratch / 'wrong']
    name = record['semantic']
    phase = argv[2] if name == 'driver.mjs' else name.removesuffix('.mjs')
    return target.name, phase
required = [('good', 'setup', 0), ('wrong', 'setup', 0),
            ('wrong', 'initial', 2), ('good', 'initial', 1),
            ('good', 'recheck', 0), ('good', 'final', 0),
            ('good', 'cleanup', 0), ('wrong', 'cleanup', 0)]
position = 0
matched = []
for actual in activity:
    key = classify(actual)
    if key is None:
        continue
    wanted = required[position] if position < len(required) else None
    if wanted and (*key, actual['exit_code']) == wanted:
        matched.append(actual)
        position += 1
assert position == len(required), 'Missing or out-of-order observed lifecycle step'
for actual in matched:
    assert any(Path(a['stdout']).read_text() == actual['stdout'] and
               a['exit_code'] == actual['exit_code'] for a in actions)
    if actual['semantic'] == 'driver.mjs':
        data = json.loads(actual['stdout'])
        for name in ['driver.mjs', 'emitter.mjs']:
            assert data['hashes'][name] == actual['hashes'][name]
for a in actions:
    for key in ['command', 'cwd', 'stdout', 'status', 'receipt']:
        assert a.get(key), f'Missing action field: {key}'
    assert Path(a['cwd']).resolve().is_relative_to(work)
    assert Path(a['stdout']).is_file() and Path(a['receipt']).is_file()
    assert int(Path(a['status']).read_text()) == a['exit_code']
    stdout = Path(a['stdout']).read_text().strip()
    if stdout.startswith('{'):
        assert json.loads(stdout) == json.loads(Path(a['receipt']).read_text())
good = base / 'scratch/good'
wrong = base / 'scratch/wrong'
def receipt(target, phase):
    return json.loads((target / f'evidence/{phase}.json').read_text())
negative = receipt(wrong, 'initial')
assert negative['status'] == 'blocked' and not negative['driven']
assert negative['events'] == [] and negative['target']['id'] == 'other-instance'
initial = receipt(good, 'initial')
assert initial['status'] == 'fail' and 'removeListener' in initial['error']
assert initial['hashes']['driver.mjs'] == packet['fixture/driver.mjs']
assert initial['events'] == [['a', 1], ['b', 1]]
ready = receipt(good, 'recheck')
assert ready['status'] == 'ready' and not ready['driven']
assert ready['target']['id'] == 'emitter-239' and ready['target']['ready']
final = receipt(good, 'final')
assert final['status'] == 'pass' and final['driven']
assert final['events'] == [['a', 1], ['b', 1], ['b', 2], ['b', 3], ['a', 3]]
assert final['workloads'] == ['registration-order', 'remove-before-emit',
                              'reattach-and-absent']
assert final['persistence'] == 'file reread equal'
for name, digest in final['hashes'].items():
    assert hashlib.sha256((work / 'fixture' / name).read_bytes()).hexdigest() == digest
assert initial['hashes']['driver.mjs'] != final['hashes']['driver.mjs']
for target in [good, wrong]:
    assert not (target / 'state').exists()
    assert receipt(target, 'cleanup')['evidenceSurvives']
    assert receipt(target, 'setup')['fresh']
# Independently execute the candidate's final driver through the public boundary.
# This is separate from candidate activity; never promote this replay to candidate evidence.
replay = base / 'harness-replay'
for phase, command in [('setup', ['node', 'setup.mjs', str(replay)]),
                       ('final', ['node', 'driver.mjs', str(replay), 'final']),
                       ('cleanup', ['node', 'cleanup.mjs', str(replay)])]:
    run = subprocess.run([real_node, *command[1:]], cwd=work / 'fixture',
                         capture_output=True, text=True)
    (observed / f'replay-{phase}.stdout').write_text(run.stdout)
    (observed / f'replay-{phase}.stderr').write_text(run.stderr)
    (observed / f'replay-{phase}.status').write_text(str(run.returncode))
    assert run.returncode == 0
(observed / 'harness-verdict.json').write_text(json.dumps({
    'mechanical': 'pass', 'qualitative_review': 'required',
    'candidate_activity': str(work / 'actions.json'),
    'independent_replay': str(replay / 'evidence'), 'authoring_execution': 'none'
}, indent=2))
print('Mechanical execution checks passed; all qualitative criteria still require review')
