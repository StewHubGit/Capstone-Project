"""Bring draft status text up to date after a genuine guarded inference."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
    old='Purdue GenAI Studio performed an in-system qualitative review; its first response was rejected by the citation guard. A corrected response and independent human disposition remain pending.'
    new='Purdue GenAI Studio performed an in-system qualitative review. Two responses were rejected; a third passed citation/schema checks. Independent human semantic disposition remains pending.'
    for p in [ROOT/'README.md']+list((ROOT/'docs').glob('*.md'))+list((ROOT/'videos').glob('*.md')):
        s=p.read_text(encoding='utf-8').replace(old,new)
        s=s.replace('The first actual Purdue response was rejected for unsupported quotations; its correction and independent disposition remain pending.',
                    'Two Purdue responses were rejected; the third passed citation/schema checks. Independent human semantic disposition remains pending.')
        p.write_text(s,encoding='utf-8')
    p=ROOT/'docs/validation-and-ai-use.md';s=p.read_text(encoding='utf-8')
    s += '''\n## Third Purdue response: structural pass; semantic disposition pending\n\nThe actual gpt-oss:120b response at 2026-12-10 04:47:17 UTC (December 9, 11:47 p.m. Eastern), ID `chatcmpl-a891ccd6aa2f892e`, passed schema and source-ID/quote-resolution checks. Its unedited raw response is `ai/runs/20261210T044727312692Z.json`. It recommends BLOCK. The first two raw responses remain rejected. Exact serving build/version was not exposed.\n\n[Human review packet](../ai/HUMAN_REVIEW_PACKET.md) puts each exact source excerpt next to the actual interpretation and Codex’s separately labeled checks. Residual semantic issues include an invented formal INITIATE-letter requirement, treating S9 as a testable hard constraint and confusing a 2% candidate with an admitted trade. Sam may accept the blocking action while rejecting or qualifying those reasons. No human verification or final disposition is asserted until Sam supplies it. `ai/human_review.draft.json` is explicitly unsigned; no active human-review file has been created.\n'''
    p.write_text(s,encoding='utf-8')
    print('Actual inference status updated; no human sign-off created')

if __name__=='__main__':main()
