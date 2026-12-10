"""Make an inspectable local review ZIP, static output and integrity inventory."""
from datetime import datetime, timezone
import hashlib
import html
import json
from pathlib import Path
import re
import sys
import zipfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from engine import ROOT,evaluate
from app import STYLE

def main():
    r=evaluate()
    delivery=json.loads((ROOT/'delivery.json').read_text(encoding='utf-8'))
    rows={
        'Historical review date':r['review_date'], 'Preparation date':r['prepared_date'],
        'Price / valuation date':r['price_date'], 'ETF endpoint':r['etf_period_end'],
        'INTC comparison price':f"${r['price']:.2f}",
        'DCF low / base / high':' / '.join(f'${r["values_per_share"][key]:.2f}' for key in ['low','base','high']),
        'Entry review threshold':f"${r['entry_review_threshold']:.2f}",
        'Endpoint downside':f"{r['scenario_loss_fraction']:.2%}",
        'Conditional maximum weight':f"about {r['maximum_conditional_weight']:.2%}",
        'Admitted INTC weight / dollars':f"{r['admitted_weight']:.2%} / ${r['admitted_usd']:,.0f}",
        'Retained research baseline':'65% SGOV / 35% VT',
        'Meridian gross / after 25bp assumed costs':f"{r['meridian_gross_arithmetic_estimate']:.2%} / {r['meridian_after_assumed_cost']:.2%}",
        'Planning hurdle':'6.50% (assumed CPI 2.50% + 4 points)',
        'Action':r['action'],'Committee ask':r['committee_ask'],
        'Unmet admission gates':', '.join(r['failed_gates']),
        'Current-use readiness':r['refresh_status'],
    }
    body=''.join(f'<tr><th>{html.escape(k)}</th><td>{html.escape(v)}</td></tr>' for k,v in rows.items())
    page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Capstone — Frozen Executed Output</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>{STYLE}</style></head><body><header><h1>Intel × Meridian · Frozen Output</h1><p>AI announcement: OpenAI Codex assisted implementation, checks and drafting. Sam's adoption of the analysis and decision remains pending; education, not investment advice.</p></header><main><div class="banner">Historical research case; not a current trade recommendation. This file is visible without running code. Start app.py for the interactive system.</div><div class="panel"><table>{body}</table><p>{html.escape(r['combined_return_reason'])}</p><p>The endpoint stress is not a probability, annual loss forecast or maximum possible loss. New risk policy and universe expansion are proposals. No live capital is authorized.</p><p>Actual AI inference/disposition, fresh human pre-run GitHub validation, independent cold review, videos/publication and submission receipt remain pending.</p></div></main></body></html>'''
    if (ROOT/'evidence/owner_decision.json').exists():
        page=page.replace("Sam's adoption of the analysis and decision remains pending", "Sam has adopted the defer/$0/revise decision")
    if (ROOT/'ai/human_review.json').exists():
        page=page.replace('Actual AI inference/disposition, fresh human pre-run GitHub validation, independent cold review, videos/publication and submission receipt remain pending.',
                          'Actual Purdue review and Sam’s qualified disposition are completed; BLOCK is retained. Fresh human pre-run GitHub validation, independent cold review, videos/publication and submission receipt remain pending.')
    verification_path=ROOT/'validation/github_validation_verification.json'
    if verification_path.exists():
        page=page.replace('Fresh human pre-run GitHub validation, independent cold review, videos/publication and submission receipt remain pending.',
                          'Prediction-before-run chronology and published result/reconciliation are verified. AI displayed the results before Sam wrote his reconciliation; a wholly AI-off reconciliation is not established. Independent human cold review, videos, final publication/access checks and submission receipt remain pending.')
    (ROOT/'results/RESULTS.html').write_text(page,encoding='utf-8')
    # Check authored capstone links; preserved component records keep their historical context.
    gaps=[]
    authored=[ROOT/'README.md',ROOT/'START_HERE.md',ROOT/'REQUIREMENTS_AUDIT.md']+list((ROOT/'docs').glob('*.md'))+list((ROOT/'ai').glob('*.md'))
    for path in authored:
        for target in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
            if target.startswith(('https:','http:','#')): continue
            target=target.split('#',1)[0]
            if not (path.parent/target).exists():gaps.append({'file':str(path.relative_to(ROOT)),'target':target})
    status={'checked_utc':datetime.now(timezone.utc).isoformat(),'authored_local_link_gaps':gaps,
            'launch_words':len((ROOT/'docs/launch-post.md').read_text(encoding='utf-8').split()),
            'review_package_only':True,'not_submission_ready':True,
            'remaining':['actual Purdue inference and substantive independent disposition','genuine fresh human AI-off prediction published before run','independent cold run','three capstone videos and actual transcripts','GitHub/manifest/access verification','Brightspace submission receipt']}
    if (ROOT/'ai/human_review.json').exists():
        status['remaining'].remove('actual Purdue inference and substantive independent disposition')
        status['ai_review_status']='COMPLETED WITH QUALIFICATIONS; BLOCK RETAINED'
    if verification_path.exists():
        status['remaining'].remove('genuine fresh human AI-off prediction published before run')
        status['remaining'].append('strict AI-off reconciliation not established; assistance disclosed for human review')
        status['locked_validation_status']='Precommit/first-run chronology verified; reconciliation has disclosed AI presentation assistance'
    if delivery.get('human_review_recorded'):
        status['remaining'].remove('independent cold run')
        status['human_review_status']=delivery['human_review_status']
        status['human_review_record']=delivery['human_review_record']
    if all(v.get('recording_reported_by_user') and v.get('youtube_url') for v in delivery['videos']):
        status['remaining'].remove('three capstone videos and actual transcripts')
        status['remaining'].append('final caption corrections/alignment, timestamp indices, face/playback/access checks')
        status['three_video_links_recorded']=True
        page=page.replace('Independent human cold review, videos, final publication/access checks and submission receipt remain pending.',
                          'Mihir’s human review is recorded with qualifications. All three recordings and YouTube links are received. Final caption alignment/corrections, playback/access checks, repository publication and submission receipt remain open.')
        (ROOT/'results/RESULTS.html').write_text(page,encoding='utf-8')
    (ROOT/'validation/package_checks.json').write_text(json.dumps(status,indent=2)+'\n')
    files=[p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and '.git' not in p.parts and '.venv' not in p.parts and p.name not in ['SHA256SUMS.txt','.env'] and not (p.name.startswith('.env.') and p.name!='.env.example')]
    hashes=[]
    for path in sorted(files):
        hashes.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(ROOT).as_posix())
    (ROOT/'SHA256SUMS.txt').write_text('\n'.join(hashes)+'\n')
    archive=ROOT.parent/'Capstone_Review_Draft.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as package:
        for path in files+[ROOT/'SHA256SUMS.txt']:
            package.write(path,path.relative_to(ROOT).as_posix())
    print(json.dumps({'zip':str(archive),'files':len(files)+1,'local_link_gaps':gaps,'launch_words':status['launch_words']}))
    if gaps:raise SystemExit(1)

if __name__ == '__main__':main()
