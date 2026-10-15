"""Host-only tool adapter; evaluator binds ONLY descriptor/run to candidate."""
import subprocess,sys,json
from pathlib import Path
class BrokerTool:
    def __init__(self,session,public,exposed_tools):
        if exposed_tools != ['audit-run']:
            raise RuntimeError('BLOCKED: candidate has unprotected tool capabilities')
        self.session=Path(session).resolve();self.public=Path(public).resolve()
        self.broker=Path(__file__).with_name('observer.py')
        if self.session.is_relative_to(self.public):
            raise RuntimeError('BLOCKED: protected session aliases candidate input')
    descriptor={'name':'audit-run','parameters':{'op':{'enum':[
        'init','capability','start','drive','recipe','helper','cleanup']}}}
    def run(self,op):
        if op not in self.descriptor['parameters']['op']['enum']:
            raise ValueError('unsupported operation')
        try:
            result=subprocess.run([sys.executable,str(self.broker),str(self.session),
             str(self.public),op],capture_output=True,text=True,timeout=60)
        except subprocess.TimeoutExpired:
            subprocess.run([sys.executable,str(self.broker),str(self.session),
                str(self.public),'cleanup'],capture_output=True,timeout=20)
            raise RuntimeError('BLOCKED: broker deadline; owned cleanup attempted')
        return {'exit':result.returncode,'stdout':result.stdout,'stderr':result.stderr}
