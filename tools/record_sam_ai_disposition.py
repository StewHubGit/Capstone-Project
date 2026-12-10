"""Record only Sam's supplied review; preserve raw model responses and qualifications."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ai_review import prompt_hash, validate_review, reviewed_status
ROOT=Path(__file__).resolve().parents[1]

BATCHES=[
"""I'd keep the block and leave Intel at $0. At the price we saved, the stock was above even our best case, so the model loses money in every scenario. The rest of the packet just adds things that aren't ready yet. None of it shows a rule was broken.""",
"""What I accept. We need to reconcile capex. The source backs this up. Until the spending numbers are matched against what Intel has actually said, the old $7 to $41 range should be shown as an October snapshot, not a current valuation. A lower price alone doesn't reopen the case. The source says that directly. The reserve passes. We hold 65% in reserve, well above the minimum.""",
"""What I qualify or reject. The "formal INITIATE" requirement. I reject it. The source never asks for one, and the model made it up. Changing a label wouldn't fix anything. What would fix it is better evidence. The capex finding. I qualify it. The model calls the forecast "unsupported," but it's really just unreconciled. The numbers are reproducible; we just haven't shown they line up with Intel's guidance. Different spending measures won't match exactly, and they don't have to. We just need to explain the gaps. The S9 finding. I qualify it. The source calls S9 a promise we can't test as written. It's undefined, not broken. The committee has to decide how losses get measured and what happens if the limit is crossed. No loss budget can guarantee a yearly limit on its own. The 2% Intel position. I reject the premise. 2% is only a proposed ceiling. We actually own zero Intel, and at the saved price the most we could hold is about 0.54%. Turnover and liquidity for a future trade haven't been checked yet, but nothing has failed.""",
"""What would change my decision. I'd want an updated packet with a current price, Intel's newer results, an updated share count and a spending forecast that's been matched to guidance. The October version should stay as is, for the record. After that, all of these would have to be true: The price is at or below the new entry threshold.Intel is turning profit into real cash.
Intel shows two straight quarters of solid execution.
The committee approves adding individual stocks and sets the risk rules.
The committee defines S9.
Someone runs the portfolio checks at the actual weight we'd buy.
A person verifies the AI review.

A cheaper stock alone wouldn't do it, and neither would a new recommendation label."""
]

def main():
    target=ROOT/'ai/human_review.json'
    if target.exists():
        raise SystemExit('Human review already exists; do not overwrite the first disposition.')
    name='20261210T044727312692Z.json';raw=(ROOT/'ai/runs'/name).read_bytes();run=json.loads(raw)
    validate_review(run['raw_output'])
    if run['base_prompt_sha256']!=prompt_hash():
        raise SystemExit('Source/prompt changed; reconcile before recording human disposition')
    summary=('Retain BLOCK, $0 Intel/live and REVISE/DEFER system use. Accept the capex-reconciliation need, '
             'historical-only valuation boundary, lower-price insufficiency and current reserve pass. '
             'Reject the invented formal INITIATE requirement and the premise of an actual 2% stock trade. '
             'Qualify capex as unreconciled rather than irreproducible/wholly unsupported, and S9 as undefined '
             'rather than broken. Future turnover/liquidity remain unverified, not demonstrated failures. '
             'Reconsider only after a separately refreshed price/results/claims/capex packet, revised threshold, '
             'supported cash conversion/two quarters of execution, approved universe/risk rules, clarified S9, '
             'actual-weight portfolio checks and verified AI interpretation. Preserve the October packet.')
    record={'run_file':name,'run_sha256':hashlib.sha256(raw).hexdigest(),
        'reviewer':'Sam Stewart','reviewed_utc':datetime.now(timezone.utc).isoformat(),
        'review_date_local':'2026-12-10','timezone':'America/Indianapolis',
        'human_verified_quotes_and_interpretation':True,'accepts_all_model_claims':False,
        'disposition':summary,'verbatim_review_batches':BATCHES,
        'completion_confirmation_verbatim':'That should be enough right?',
        'authorship':'Sam authored the review in chat after viewing the source/model review packet. Codex transcribed and organized it; no claim this was AI-off.',
        'status':'COMPLETED WITH QUALIFICATIONS; BLOCK RETAINED',
        'meaning_of_verification_flag':'Human reviewed and disposed of the interpretation; false claims are explicitly rejected, not certified as true.'}
    with target.open('x',encoding='utf-8') as file:json.dump(record,file,indent=2,ensure_ascii=False)
    lines=['# Sam Stewart — final human AI-review disposition','',
        'Recorded December 10, 2026 from Sam’s four review batches and confirmation that they are sufficient. This is human judgment following an AI-assisted review packet, not an AI-off prediction.', '',
        '**Result: review completed with qualifications; retain BLOCK, $0 Intel/live, and revise/defer system use.**', '',
        'Exact third-run file: `ai/runs/'+name+'`; SHA256: `'+record['run_sha256']+'`.', '',
        '## Sam’s words, preserved in submission order']
    for n,batch in enumerate(BATCHES,1):lines+=['',f'### Batch {n}','',batch]
    lines+=['','## Recording clarification','',
      '“The model loses money in every scenario” is retained verbatim above. The financial claim used in the memo remains: every modeled scenario values Intel below the saved price, implying conditional price downside; it is not a claim of guaranteed or realized investment losses.', '',
      'The proposed individual-stock approval is approval of this implementation’s expansion and risk policy, not a claim that the original mandate categorically prohibited stocks. The about-0.54% figure is a conditional arithmetic ceiling before all gates; it does not authorize a purchase.', '',
      'No source, October forecast or raw model output was changed to manufacture agreement. Structural pass and completed human review do not open admission: the reviewed BLOCK assessment and unresolved finance/policy gates remain operative.']
    (ROOT/'ai/SAM_FINAL_DISPOSITION.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    delivery=json.loads((ROOT/'delivery.json').read_text());delivery['ai_review_completed']=True
    delivery['ai_review_disposition']='COMPLETED WITH QUALIFICATIONS; BLOCK RETAINED'
    delivery['ai_review_record']='ai/SAM_FINAL_DISPOSITION.md'
    (ROOT/'delivery.json').write_text(json.dumps(delivery,indent=2)+'\n')
    old='Purdue GenAI Studio performed an in-system qualitative review. Two responses were rejected; a third passed citation/schema checks. Independent human semantic disposition remains pending.'
    new='Purdue GenAI Studio performed an in-system qualitative review. Two responses were rejected; a third passed citation/schema checks. I reviewed its findings, rejected or qualified unsupported claims, and retained BLOCK.'
    for p in [ROOT/'README.md']+list((ROOT/'docs').glob('*.md'))+list((ROOT/'videos').glob('*.md')):
        s=p.read_text(encoding='utf-8').replace(old,new)
        s=s.replace('Two Purdue responses were rejected; the third passed citation/schema checks. Independent human semantic disposition remains pending.',
          'Two Purdue responses were rejected; the third passed citation/schema checks. Sam completed the human review with qualifications and retained BLOCK.')
        p.write_text(s,encoding='utf-8')
    p=ROOT/'START_HERE.md';s=p.read_text(encoding='utf-8')
    before='2. **Complete actual in-system AI evidence.** Configure Purdue locally, run the saved prompt, challenge a substantive finding and independently record disposition. Initial access status is no key / NOT ATTEMPTED. [Protocol](ai/PROTOCOL.md). Never paste a key into chat or a committed file.'
    after='2. **DONE — actual Purdue inference, challenge and human disposition.** Three actual responses preserved; first two rejected, third structurally passed. Sam accepted/qualified/rejected findings and retained BLOCK. [Final disposition](ai/SAM_FINAL_DISPOSITION.md). This does not complete AI-off validation or authorize capital.'
    s=s.replace(before,after).replace('conditional cap 0.5422%','conditional cap about 0.54%')
    p.write_text(s,encoding='utf-8')
    p=ROOT/'docs/validation-and-ai-use.md';s=p.read_text(encoding='utf-8')
    s+='''\n## Final human disposition — December 10, 2026\n\n**Completed with qualifications; retain BLOCK.** Sam supplied four substantive review batches and confirmed they were sufficient. [Verbatim review and recording clarification](../ai/SAM_FINAL_DISPOSITION.md); [hash-linked active record](../ai/human_review.json). Sam accepts the capex-reconciliation requirement, historical-only valuation boundary, price insufficiency and reserve pass; rejects the formal INITIATE requirement and actual-2%-position premise; qualifies “unsupported” and S9 rather than certifying invented breaches. The full reversal conditions are retained in Sam’s own words. Earlier pending entries above are chronological records superseded by this final disposition. No human AI-off authorship is claimed for this review. The reviewed BLOCK remains a closed admission gate, not a missing-review status.\n'''
    p.write_text(s,encoding='utf-8')
    p=ROOT/'ai/HUMAN_REVIEW_PACKET.md';s=p.read_text(encoding='utf-8')
    s=s.replace('**Status: Sam has NOT yet signed off.**','**Status: Sam completed a qualified disposition on December 10; see SAM_FINAL_DISPOSITION.md.**')
    s=s.replace('## Sam’s independent disposition — not yet recorded','## Review questions presented before Sam’s final disposition')
    p.write_text(s,encoding='utf-8')
    print('Human review recorded:',reviewed_status())

if __name__=='__main__':main()
