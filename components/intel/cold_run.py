"""Create a fresh dependency-free virtual environment and checkout; log full run.

No existing output or Python cache is copied. No package installation or network
access is used. Fresh workspace is retained for inspection, never auto-deleted.
"""
from datetime import datetime,timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
WORKSPACE=ROOT.parent


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    started=datetime.now(timezone.utc)
    sandbox=WORKSPACE/'tmp'/('intel_cold_'+started.strftime('%Y%m%dT%H%M%S%fZ'))
    sandbox.mkdir(parents=True,exist_ok=False)
    checkout=sandbox/'checkout';project=checkout/'Project1_Intel';project.mkdir(parents=True)
    # Source, manually authored docs, input fixtures and raw primary sources only.
    generated={'RESULTS.md','report.html','CHECKS.md','SOURCES.md','HISTORY.md','ASSUMPTIONS.md'}
    for src in ROOT.glob('*'):
        if src.is_file() and src.name not in generated:shutil.copy2(src,project/src.name)
    (project/'evidence').mkdir()
    for src in (ROOT/'evidence').glob('*.html'):shutil.copy2(src,project/'evidence'/src.name)
    (project/'validation').mkdir()
    for name in ['training_expected_capture.json','ai_directional_precommit.json','ai_directional_precommit.sha256','human_prediction_pending.json','AI_OUTPUT_REVIEW.md',
                 'human_prediction_sealed.json','human_prediction_sealed.sha256','human_changed_input_result.json','human_prediction_received.json','human_prediction_received.sha256','human_prediction_verbatim.txt','NWC_TEST_BACKGROUND.md']:
        src=ROOT/'validation'/name
        if src.exists():shutil.copy2(src,project/'validation'/name)
    for name in ['proforma.py','Lab_09_Pro_Forma.md']:
        source=WORKSPACE/name
        if not source.exists():source=WORKSPACE/'Coursework_Intel'/name
        shutil.copy2(source,checkout/name)
    peer=checkout/'SamStewart'/'Intel-research';peer.mkdir(parents=True)
    for src in (WORKSPACE/'SamStewart'/'Intel-research').glob('*'):
        if src.is_file():shutil.copy2(src,peer/src.name)
    if (project/'outputs').exists() or (project/'__pycache__').exists():raise AssertionError('Cold-run source contaminated with old outputs/cache')
    env={k:v for k,v in os.environ.items() if k.upper() in {'SYSTEMROOT','WINDIR','COMSPEC','TEMP','TMP','PATHEXT'}}
    env.update(PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1',PYTHONIOENCODING='utf-8')
    commands=[]
    def execute(command,label):
        timestamp=datetime.now(timezone.utc).isoformat()
        p=subprocess.run(command,cwd=checkout,env=env,capture_output=True,text=True,encoding='utf-8',timeout=120)
        commands.append({'label':label,'started_at_utc':timestamp,'command':command,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
        print(label+': exit '+str(p.returncode),flush=True)
        if p.returncode:raise RuntimeError(label+' failed: '+p.stderr)
        return p.stdout
    status='PASS'
    try:
        execute([sys.executable,'-B','-m','venv','--without-pip',str(sandbox/'venv')],'Create fresh virtual environment (no pip/dependencies)')
        python=sandbox/'venv'/'Scripts'/'python.exe'
        env['PATH']=str(python.parent)+os.pathsep+str(Path(env.get('SYSTEMROOT','C:/Windows'))/'System32')
        execute([str(python),'-B','-c','import sys,site; print(sys.version); print("prefix:",sys.prefix); print("base_prefix:",sys.base_prefix); print("user_site_enabled:",site.ENABLE_USER_SITE); print("path:",sys.path)'],'Record fresh interpreter and isolation')
        for script,args in [('document_inputs.py',[]),('model.py',['--export']),('verify.py',[]),('validation_suite.py',[])]:
            execute([str(python),'-B',str(project/script),*args],script+' '+' '.join(args))
        original=json.loads((ROOT/'outputs'/'results.json').read_text(encoding='utf-8'))
        fresh=json.loads((project/'outputs'/'results.json').read_text(encoding='utf-8'))
        if original!=fresh:raise AssertionError('Cold-run results differ from canonical saved result')
        if any(project.rglob('__pycache__')):raise AssertionError('Unexpected Python bytecode cache')
        comparisons={'canonical_results_sha256':sha(ROOT/'outputs'/'results.json'),
          'cold_results_sha256':sha(project/'outputs'/'results.json'),'json_exactly_equal':True,
          'source_inputs_sha256':sha(project/'inputs.json'),'source_engine_sha256':sha(project/'model.py')}
    except Exception as error:
        status='FAIL';comparisons={'failure':str(error)}
    record={'status':status,'started_at_utc':started.isoformat(),'finished_at_utc':datetime.now(timezone.utc).isoformat(),
      'fresh_workspace':str(sandbox),'environment':'New stdlib-only venv --without-pip; no inherited PYTHONPATH or user site; fresh checkout; no copied model outputs/cache; no network',
      'commands':commands,'result_comparison':comparisons,
      'scope_note':'The original published starter answer-key provenance remains pending. If a sealed human first-run record exists, this cold run verifies its hash/timestamp and replays the result; it never fabricates a first-run prediction or replaces its original execution date.'}
    folder=ROOT/'validation'
    for name in ['cold_run_log.json','COLD_RUN.md']:
        old=folder/name;archive=folder/('initial_'+name)
        if old.exists() and not archive.exists():shutil.copy2(old,archive)
    (folder/'cold_run_log.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
    lines=['# Cold-run log',f"Status: **{status}**. Start {record['started_at_utc']}; finish {record['finished_at_utc']}.",record['environment'],
      f'Fresh directory retained: `{sandbox}`.',record['scope_note']]
    for step in commands:
        lines.extend(['## '+step['label'],f"Start: {step['started_at_utc']}; exit: {step['exit_code']}",
          'Command: `'+subprocess.list2cmdline(step['command'])+'`','```text\n'+step['stdout']+step['stderr']+'```'])
    lines.extend(['## Reconciliation','```json\n'+json.dumps(comparisons,indent=2)+'\n```'])
    (folder/'COLD_RUN.md').write_text('\n\n'.join(lines)+'\n',encoding='utf-8')
    print('Cold run '+status+'; logs saved in validation/',flush=True)
    if status!='PASS':raise SystemExit(1)


if __name__=='__main__':main()
