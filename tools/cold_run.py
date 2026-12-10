"""Fresh checkout + empty venv + README commands; automated, not human cold review."""
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
import urllib.request
import uuid

ROOT = Path(__file__).resolve().parents[1]
def main():
    started = time.monotonic()
    fresh = ROOT.parents[1]/'tmp'/('capstone_cold_'+uuid.uuid4().hex[:10])
    shutil.copytree(ROOT,fresh,ignore=shutil.ignore_patterns('__pycache__','.venv','.git'))
    log = {'actor':'OpenAI Codex automated cold run; human README-only review still pending',
           'utc':datetime.now(timezone.utc).isoformat(),'checkout':str(fresh),
           'host_python':sys.version,'commands':[],'first_failure':None,'response':None}
    def execute(args):
        result = subprocess.run(args,cwd=fresh,text=True,capture_output=True,timeout=90)
        log['commands'].append({'command':args,'returncode':result.returncode,'stdout':result.stdout[-12000:],'stderr':result.stderr[-12000:]})
        if result.returncode:
            log['first_failure'] = log['commands'][-1]
            raise RuntimeError('Cold command failed')
    try:
        execute([sys.executable,'-m','venv','--without-pip',str(fresh/'.venv')])
        python = fresh/'.venv'/('Scripts/python.exe' if sys.platform == 'win32' else 'bin/python')
        execute([str(python),'engine.py'])
        execute([str(python),'tools/check_capstone.py'])
        process = subprocess.Popen([str(python),'app.py','--port','0'],cwd=fresh,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        try:
            line = process.stdout.readline().strip()
            url = line.split('Committee Desk: ',1)[1]
            with urllib.request.urlopen(url,timeout=10) as response:
                page = response.read().decode()
            if '$24.99' not in page or 'Committee Desk' not in page:
                raise RuntimeError('Visible dashboard headline missing')
            with urllib.request.urlopen(url+'/api/result',timeout=10) as response:
                result = json.loads(response.read())
            log['http'] = {'url':url,'status':200,'action':result['action'],'base_value':result['values_per_share']['base']}
        finally:
            process.terminate()
            process.communicate(timeout=10)
        log['success'] = True
    except Exception as error:
        log['success'] = False
        log['exception'] = str(error)
    log['elapsed_seconds'] = round(time.monotonic()-started,2)
    (ROOT/'validation/cold_run.json').write_text(json.dumps(log,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:log[k] for k in ['success','elapsed_seconds','first_failure']}))
    sys.exit(0 if log['success'] else 1)

if __name__ == '__main__':
    main()
