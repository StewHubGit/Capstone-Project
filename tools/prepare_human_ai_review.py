"""Expose actual model findings and source text without fabricating human approval."""
import hashlib
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ai_review import validate_review
ROOT=Path(__file__).resolve().parents[1]

def main():
    name='20261210T044727312692Z.json'
    path=ROOT/'ai/runs'/name;raw=path.read_bytes();run=json.loads(raw)
    result=validate_review(run['raw_output'])
    notes=[
      'The quote supports conditionality, not an independent committee rule requiring a formal INITIATE letter. The model invents that procedural requirement. A price below the threshold still needs execution evidence; the valuation must be substantively reassessed, not approved by changing a label.',
      'The need to reconcile spending assumptions is supported. Qualify "unsupported": the model is numerically reproducible but not demonstrated consistent with guidance. Cash payments, economic additions, vendor financing and forecasts are not identical measures. A justified forecast need not mechanically equal guidance; definitions and divergences must be reconciled. Later disclosures stay in a separate dated audit.',
      'The source expressly classifies S9 as an unverifiable promise as stated, not a presently testable hard constraint. A quantitative scenario-loss budget alone cannot guarantee a calendar-year loss ceiling. The committee must clarify measurement, policy response and the objective; do not claim an observed loss breach.',
      'The current 65% reserve passes the selected reserve screen. The 2% figure is a candidate maximum, not an admitted trade; the actual admitted stock weight is zero and the conditional cap at the saved price is about 0.54%. Turnover and liquidity for a future trade remain unestablished, not demonstrated failures of the current holdings.'
    ]
    lines=['# Human review of the actual Purdue response','',
      '**Status: Sam has NOT yet signed off.** This packet was prepared by Codex. The comments below are AI-assisted checks, not Sam\'s independent disposition. Read the quoted evidence and decide what you accept, qualify or reject.', '',
      f"Model: **{run['exposed_model']}**; serving build/version not exposed. Request: {run['interaction_utc']} (December 9, 11:47 p.m. Eastern). Model verdict: **{result['verdict']}**. Citation/schema validation passed; semantic correctness is not certified.", '',
      'Raw run: `ai/runs/'+name+'`; SHA256: `'+hashlib.sha256(raw).hexdigest()+'`.', '',
      'The raw response is preserved. Exact quotations below are resolved from source-derived IDs, not rewritten to rescue prior failed quotations.']
    for n,(finding,note) in enumerate(zip(result['findings'],notes),1):
        lines += ['',f'## Finding {n} — {finding["source_id"]} / {finding["quote_id"]}', '',
                  '**Exact source excerpt:**','', '> '+finding['quote'].replace('\n','\n> '), '',
                  '**Actual model interpretation:**', '',finding['interpretation'], '',
                  '**Actual model decision effect:**','',finding['decision_effect'],'',
                  '**Codex check — for Sam to verify:**','',note]
    lines += ['', '## Model reversal condition (unedited)', '',result['reversal_condition'], '',
      '## Sam’s independent disposition — not yet recorded', '',
      '1. Does the evidence support keeping BLOCK / $0 / revise? Explain your reason in your own words.',
      '2. Which model findings do you accept, qualify or reject after comparing the text above? In particular, is a formal INITIATE letter actually established by the source?',
      '3. What evidence would justify reconsideration, and what can the current model not establish?', '',
      'A human may accept a BLOCK recommendation while rejecting unsupported reasons. Do not approve the whole response merely because it agrees with the desired action. Respond in the capstone conversation after checking this packet; Codex can then record your actual words and the run hash. No API key or new model call is needed for this review.']
    (ROOT/'ai/HUMAN_REVIEW_PACKET.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    draft={'run_file':name,'run_sha256':hashlib.sha256(raw).hexdigest(),'reviewer':'',
           'reviewed_utc':'','human_verified_quotes_and_interpretation':False,'disposition':'',
           'status':'PENDING; populated identity/hash only. No human approval asserted.'}
    (ROOT/'ai/human_review.draft.json').write_text(json.dumps(draft,indent=2)+'\n')
    print('Prepared ai/HUMAN_REVIEW_PACKET.md; human sign-off remains pending')

if __name__=='__main__':main()
