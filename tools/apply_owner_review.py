"""Apply Sam's explicit decision adoption and source-checked editorial review."""
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from engine import ROOT, evaluate, intel

def main():
    archive=ROOT.parent/'Capstone_Revision_Archive'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    archive.mkdir(parents=True,exist_ok=False)
    for name in ['README.md','START_HERE.md','docs/decision-memo.md','docs/validation-and-ai-use.md',
                 'docs/launch-post.md','videos/VIDEO_1_BUILD_WITH_AI.md','videos/VIDEO_2_TECHNICAL.md',
                 'videos/VIDEO_3_COMMITTEE.md','delivery.json']:
        dst=archive/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,dst)
    owner={'recorded_utc':datetime.now(timezone.utc).isoformat(),'source':'Sam\'s explicit message in the capstone session',
      'decision_approved':True,'ownership_confirmed':True,
      'verbatim_decision':'Yes, I agree. Defer, commit $0, and send the system back for revision is the right call.',
      'financial_action':'DEFER; $0 LIVE','system_recommendation':'REVISE; DEFER DECISION USE',
      'interpretation':'Lead with model-implied valuation gap; governance gates are additional independent safeguards.',
      'scope':'Personal decision adoption only. Does not certify Purdue output, fresh AI-off prediction, human cold run, video or submission completion.'}
    (ROOT/'evidence/owner_decision.json').write_text(json.dumps(owner,indent=2)+'\n',encoding='utf-8')
    d=json.loads((ROOT/'delivery.json').read_text())
    d['ownership_confirmed']=True;d['decision_confirmed_by_user']=True
    d['ownership_confirmation_record']='evidence/owner_decision.json'
    (ROOT/'delivery.json').write_text(json.dumps(d,indent=2)+'\n')
    r=evaluate();base=r['values_per_share']['base'];high=r['values_per_share']['high'];low=r['values_per_share']['low'];p=r['price']
    inputs=intel.load();bridge,rows=intel.forecast(inputs)
    reverse=intel.reverse(inputs,bridge,rows)
    diagnostic={
      'price':p,'price_to_base':p/base,'price_to_high':p/high,
      'model_implied_price_downside':{k:1-v/p for k,v in r['values_per_share'].items()},
      'fall_to_review_threshold':1-r['entry_review_threshold']/p,
      'reverse_dcf':reverse,
      'reinvestment_constraints':{'terminal_growth':inputs['assumptions']['terminal_growth'],
         'terminal_roic':inputs['assumptions']['terminal_roic'],
         'terminal_reinvestment_fraction_of_nopat':inputs['assumptions']['terminal_growth']/inputs['assumptions']['terminal_roic'],
         'base_capex_to_revenue':inputs['cases']['base']['capex_ratio'],
         'terminal_gross_margin':inputs['cases']['base']['gross_margin'][-1]},
      'funding_audit':{'offering_included':inputs['offering'],'diluted_claims_bn':intel.shares(inputs),
          'share_basis':'prospective claim estimate, not Q4 weighted-average diluted EPS shares',
          'capex_2026_h2_bn':bridge['h2']['capex'],'capex_2027_bn':rows[0]['capex'],
          '2026_cash_capex_screen_bn':6.192+1.423+bridge['h2']['capex'],
          'cash_capex_screen_limit':'H1 investing plus vendor-financing payments plus modeled H2 economic spending; not a fully reconciled gross-additions guidance comparison'},
      'refresh_disposition':'REBUILD REQUIRED FOR CURRENT USE. Existing funding inclusion confirmed; capital-spending guidance not reconciled. Preserve frozen October valuation as historical diagnostic.',
      'not_claimed':['realized or guaranteed losses','unique market-implied operating plan','current fair value','completed guidance-consistent model rebuild']}
    (ROOT/'validation/valuation_diagnostics.json').write_text(json.dumps(diagnostic,indent=2)+'\n')
    new_ownership='**Ownership statement:** The analysis and the decision are mine; education, not investment advice.'
    old_ownership='**Ownership statement — draft for Sam to review and adopt:** “The analysis and the decision are mine; education, not investment advice.”'
    for path in [ROOT/'README.md']+list((ROOT/'docs').glob('*.md'))+list((ROOT/'videos').glob('*.md')):
        s=path.read_text(encoding='utf-8').replace(old_ownership,new_ownership)
        s=s.replace('0.5422%','about 0.54%')
        s=s.replace('three points above the supported base path','three percentage points of revenue above the supported base capex/revenue path')
        s=s.replace('S9\'s unresolved calendar-year loss rule','the mandate’s unresolved calendar-year loss limit (S9: no calendar-year loss greater than 10%, with measurement and breach response unspecified)')
        s=s.replace('Sam must review and adopt the analysis and decision','Sam has reviewed and adopted the defer/$0/revise decision')
        path.write_text(s,encoding='utf-8')
    print(archive)

if __name__ == '__main__':main()
