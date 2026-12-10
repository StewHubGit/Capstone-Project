# Locked Changed-Input Record — human prediction

**Complete: prediction recorded before execution; human AI-off authorship confirmed.** Prediction author: Sam Stewart. AI-assisted background preparation is separately disclosed; AI did not write the prediction. The text is preserved verbatim below.

| Record field | Value |
| --- | --- |
| Input / units | Operating NWC / annual revenue, decimal fraction; 12% to 14%, +2 percentage points |
| Old / new | 0.12 / 0.14 |
| Human AI-off confirmation | User answered Yes to the direct authorship/AI-off question |
| Precommit UTC | 2026-10-20T02:30:52.409460+00:00 |
| First execution UTC | 2026-10-20T02:30:52.474816+00:00 |
| Precommit SHA256 | f5660b6d0e3faad7df2ad1f843bb89788d714f17e6976270b3fdc65abb6b2c23 |
| Canonical input SHA256 | b331d197bf3b6d5adb54e1a837c04ac628eabc9e2ca450231099863c85188953 |
| Valuation engine SHA256 | 9f28cef0f17f32e4091122481db6c30f22cddcf6850cac121f314f3996c4d637 |
| First-run script SHA256 | d8d4bd395ff17d2a772789ad77811c7d7f7dc774f67cae9328fb71ce1d7dbc19 |
| Hash convention | SHA256 of original sealed file bytes; digest in sidecar/result, not recursively inside the sealed file |
| Version control | Timestamped SHA256 precommit retained; no Git commit is claimed |

## Expected versus actual

| Output | Human pre-run expectation | Actual result | Assessment |
| --- | --- | --- | --- |
| Annual FCFF | Lower each forecast year | Lower in all five years | Match |
| H2 NWC step-up | About $1.25bn | $1.250bn | Match |
| Explicit-period PV loss | About $0.45bn | $0.442695bn | Consistent with estimate |
| Total equity-value loss | About $1.7bn | $1.684456bn | Consistent with estimate |
| Terminal value | Little to no change | Unchanged | Match |
| Value/share | $24.50-$24.70, down from about $24.99 | $24.98816 to $24.68179 | Inside predicted range |
| Committee action | Watch/defer unchanged | Watch/defer remains; no initiation at the dated price | Match |

| Year | Base FCFF ($bn) | Changed FCFF ($bn) | Change ($bn) |
| --- | --- | --- | --- |
| 2027 | 3.687800 | 3.560900 | -0.126900 |
| 2028 | 7.016416 | 6.886211 | -0.130205 |
| 2029 | 10.425732 | 10.306874 | -0.118858 |
| 2030 | 13.112600 | 12.998677 | -0.113923 |
| 2031 | 15.391382 | 15.293400 | -0.097983 |

## Diagnosis and no-change reason

Directions match the human precommit. Actual per-share direction reflects both operating cash investment and the elapsed-2026 cash bridge. Watch/defer remains because price exceeds revised value and operating evidence is still required. Terminal NOPAT, growth and ROIC are fixed, so total terminal reinvestment and terminal FCFF remain unchanged; only the working-capital/capex split changes. The 2026 step-up is split between elapsed cash in the equity bridge and remaining-stub FCFF, not charged twice.

Per-share change is $-0.306370 (-1.226%). The equity-value loss decomposes into $0.782967bn less estimated valuation-date cash, $0.458794bn lower PV of remaining-2026 FCFF, and $0.442695bn lower PV of the five annual cash flows. The full $1.25bn H2 working-capital step is split across elapsed cash and remaining-period cash flow, avoiding double counting. The 2026 effect exceeds the five-year explicit effect, as predicted.

The base assumption remains 12%; the 14% case is a controlled sensitivity, not a new observed Intel fact. The structural caveat about fixed operating assets and less operating-liability financing is retained.

## Verbatim human prediction

> My prediction: NWC/revenue from 12% to 14%
> 
> FCFF: lower every forecast year, but only slightly.
> The model deducts the change in NWC, not the full balance, so each year’s NWC investment rises from 12% to 14% of the revenue increase. That is about 1.17x the baseline amount. The bigger hit is the 2026 bridge.
> Because the higher ratio also applies to the remaining 2026 estimate, the jump to the new balance level happens there. Revenue implied for 2026 is about $62.5B, so 2 points of revenue is up to about $1.25B more cash tied up. That lowers starting cash in the valuation. I expect this one time step up to matter more than the five forecast years combined.
> 
> Terminal value: little to no change.
> Terminal reinvestment comes from growth and terminal ROIC, not the NWC ratio. So I don’t expect the terminal value to move much.
> 
> Value per share: down modestly.
> About $1.25B from the bridge plus about $0.45B in PV from the explicit years comes to roughly $1.7B of lost value. Spread across Intel’s share count, that’s a few tenths of a dollar. My estimate is about $24.5 to $24.7, down from $24.99.
> 
> Committee action: no change. Stay at watch/defer.
> A drop of well under 2% doesn’t come close to the gap between roughly $25 of value and the $92.03 market price. The direction is negative, but it’s too small to change the decision.
> 
> One caveat: this scenario only means less supplier and operating liability financing, with operating assets held at 44%. It isn’t evidence that Intel is collecting from customers more slowly or building inventory, so I wouldn’t read it as a view on how Intel actually operates.

## Evidence files

[Sealed precommit](human_prediction_sealed.json), [SHA256 sidecar](human_prediction_sealed.sha256), [first-run actuals](human_changed_input_result.json), [original received prediction](human_prediction_received.json), [AI-assisted background](NWC_TEST_BACKGROUND.md). Replay checks read the first-run record; they do not replace or redate it.
