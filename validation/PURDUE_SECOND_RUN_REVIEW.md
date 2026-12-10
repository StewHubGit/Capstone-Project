# Actual Purdue follow-up — preserved rejection and citation-interface repair

**Request:** 2026-12-10 04:43:59 UTC (December 9, 11:43 p.m. Eastern). **Returned model:** gpt-oss:120b; serving version/build not exposed. **Response ID:** chatcmpl-a8edd54e6a9650fd. **Saved response:** `ai/runs/20261210T044413802997Z.json`.

The follow-up corrected the stock/bond classification and recognized the 65% whole-portfolio reserve. Its I1, M1 and R1 quote fields match the supplied source snapshots. Its E1 quotation does not: at least one regular hyphen was changed to a Unicode nonbreaking hyphen in “gross-additions.” The unchanged strict exact-text guard therefore rejected it. This raw response remains unedited and unaccepted.

The response also continues to overstate an analyst recommendation as an authority that must issue an INITIATE amendment. Sam must assess that interpretation; agreement on BLOCK alone does not authenticate the reasoning. Unresolved capex, loss-rule definition and implementation evidence remain material.

**Repair:** the next prompt supplies a deterministic quote catalog extracted directly from the source text. The model selects a source_id/quote_id pair rather than reproducing punctuation. Code rejects unknown IDs, mismatched source IDs and any catalog text that is not an exact contiguous bounded source excerpt. The resolved output displays the exact catalog text. Legacy free-text quotes still face the original strict guard; neither prior response is retroactively repaired or accepted. Tests retain both actual rejections and check correct ID resolution and cross-source rejection.

This is a prospective interface change, not evidence that the previous generated quotation was exact. It prevents a copying/typography problem from masking the substantive task: interpreting whether cited evidence supports the decision and what remains unknown. A third actual response and independent human semantic disposition remain pending. No API key was stored and no running application terminal was interrupted.
