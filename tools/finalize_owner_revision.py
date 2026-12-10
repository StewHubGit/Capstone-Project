"""Reconcile authored surfaces with the source-checked owner revision."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def edit(name,pairs):
    p=ROOT/name;s=p.read_text(encoding='utf-8')
    for before,after in pairs:s=s.replace(before,after)
    p.write_text(s,encoding='utf-8')

def main():
    edit('README.md',[
      ('**Review draft; not yet a complete submission.**','**Decision adopted by Sam; package not yet a complete submission.**'),
      ('**Financial action:** defer the Intel addition; $0 live capital.','**Financial action:** defer the Intel addition; $0 live capital. Every modeled case values Intel below the saved $92.03 price; governance gates are additional safeguards.'),
      ('[Launch draft](docs/launch-post.md) · [Manifest](SUBMISSION_MANIFEST.md).','[Launch draft](docs/launch-post.md) · [Manifest](SUBMISSION_MANIFEST.md) · [Source-checked refresh audit](validation/REFRESH_AUDIT.md).'),
      ('A lower price alone is insufficient.','A lower price alone is insufficient. The capex outlook remains unreconciled, so rebuild is already required for current use; October results remain historical diagnostics.')])
    edit('START_HERE.md',[
      ('1. **Review/adopt the actual decision and disclosures.** Choose whether this Intel–Meridian integration represents the capstone you want. Current draft action is $0 Intel/live; committee asks revise/defer. No first-person reflection or personal ownership has been fabricated.',
       '1. **DONE — Sam adopted the decision.** Defer, $0 live and revise/defer system use. The valuation-first memo, existing reverse DCF and source-checked refresh audit now explain the primary rationale. Independent personal reflection still belongs to Sam; no API, AI-off or recording evidence is implied by decision adoption.'),
      ('## Evidence boundaries','## Source-checked review\n\nThe offering was already included; do not double-count it. Capex guidance is not reconciled, so a rebuild is required for current use. The other AI’s December 4 $63.04 claim was corrected to $58.51 in the audit, without mixing later data into the October model. See `validation/REFRESH_AUDIT.md` and `validation/EXTERNAL_AI_REVIEW.md`.\n\n## Evidence boundaries')])
    edit('docs/launch-post.md',[
      ('That result is the product\'s central output. A useful analytical tool needs to make refusal as legible as an attractive scenario.',
       'Every modeled valuation lies below the saved price; the financial gap leads the decision. Governance gates provide additional safeguards. These conditional model comparisons do not guarantee future losses.'),
      ('Remaining work is explicit: personal review, actual AI evidence, fresh AI-off validation, independent cold review, accessible repository and videos, and a verified submission receipt.',
       'Sam has adopted defer, zero live capital and revision. The source audit confirms offering inclusion but requires a capex rebuild for current use. Actual AI evidence, fresh AI-off validation, independent cold review, accessible repository/videos and a verified submission receipt remain pending.')])
    for name in ['videos/VIDEO_1_BUILD_WITH_AI.md','videos/VIDEO_2_TECHNICAL.md','videos/VIDEO_3_COMMITTEE.md']:
        edit(name,[
          ('after Sam adopts them','now that Sam has adopted the decision'),
          ('Speak both opening statements.','Speak both opening statements. Sam has adopted the defer/$0/revise decision.'),
          ('about zero point five-four percent','about zero point five-four percent'),
          ('{r[', '{r[')])
        p=ROOT/name;s=p.read_text(encoding='utf-8')
        s += '\n**Source-checked revision cue:** Lead with every modeled case valuing Intel below the saved price: 3.68× base and 2.25× high, with roughly 55%–92% scenario-implied price downside. This is not a guarantee of realized losses. The reverse DCF already exists: 79.7% terminal EBIT margin versus 50% gross margin, retaining 3% growth/12% ROIC (25% of terminal NOPAT reinvested). The offering is included; capex guidance is unreconciled and rebuild is required for current use. Only the 6.33% after-cost estimate misses 6.50%; gross 6.58% exceeds it. Use “about 0.54%” and specify capex percentage points OF REVENUE. S9 means the unresolved 10% calendar-year loss rule.\n'
        p.write_text(s,encoding='utf-8')
    edit('REQUIREMENTS_AUDIT.md',[
      ('Sam adoption pending','Sam adopted decision December 9'),
      ('actual spoken videos/ownership adoption pending','ownership adopted; actual spoken videos pending'),
      ('821 words including opening disclosure at initial build','Approximately 800 words including opening disclosures; revised after owner review'),
      ('Complete genuine pending evidence must be completed','Genuine pending evidence must be completed')])
    p=ROOT/'docs/validation-and-ai-use.md';s=p.read_text(encoding='utf-8')
    s += '''\n## Owner review and source-checked revision — December 9\n\nSam explicitly adopted defer/$0 live and revise/defer system use; [verbatim decision record](../evidence/owner_decision.json). The memo now leads with the valuation gap and surfaces the existing reverse DCF. [Executed valuation/financing diagnostics](../validation/valuation_diagnostics.json), [refresh audit](../validation/REFRESH_AUDIT.md) and [external AI disposition](../validation/EXTERNAL_AI_REVIEW.md) preserve the checks. Exact tool/model/version of the other AI were not exposed in the pasted response; no identity is invented. Unsupported consensus and incorrect dated-price claims are not propagated.\n\nThe offering is included; capex is NOT demonstrated to incorporate guidance. `capex_guidance_reconciled=false` is now an explicit admission gate. Current-use rebuild is already required, even though historical arithmetic reproduces. The old model and sources remain unchanged. Only the after-assumed-cost ETF estimate (6.33%) misses the 6.50% proxy; gross (6.58%) exceeds it. Scenario-implied price gaps are not certain or realized losses. The 20% capstone margin of safety is a disclosed new policy versus the original component’s 25%. No genuine AI-off prediction or current valuation has been manufactured.\n'''
    p.write_text(s,encoding='utf-8')
    for name in ['docs/interface-risk-register.md','docs/failure-budget.md']:
        p=ROOT/name;s=p.read_text(encoding='utf-8')
        s += '\n**December 9 review disposition:** Capex-guidance reconciliation is an unresolved model-risk exception and explicit admission gate; rebuild is already required for current use. Owner decision adopted; actual Purdue/AI-off/video evidence remains pending.\n'
        p.write_text(s,encoding='utf-8')
    print('Owner-review surfaces reconciled')

if __name__=='__main__':main()
