# Background for the human NWC prediction

This explanation was prepared as AI-assisted educational context before the human prediction, while its fields were blank and the 12%-to-14% changed case had not been executed. Sam subsequently supplied the prediction and explicitly confirmed AI-off authorship. See [the completed locked record](LOCKED_CHANGED_INPUT_RECORD.md) for the later sealed first run and results. This prior background assistance remains disclosed; the entire preparation is not described as AI-free.

Noncash operating NWC means operating current assets minus operating current liabilities, excluding cash, investments treated as liquid cash, financing debt and the reclassified escrow derivative. It approximates funds committed to customer receivables, inventory and other operating balances after suppliers/accruals provide financing. It is a balance-sheet stock, not an annual expense.

The test changes NWC / annual revenue from 0.12 to 0.14, a 2 percentage-point change (16.7% relative increase in the ratio). All other independent assumptions remain at base. Revenue, operating margins, gross capex, D&A, WACC, growth and share inputs are not independently changed. Linked cash, liabilities, financing and valuation recalculate.

This model holds operating current assets at 44% of revenue and derives operating current liabilities = operating current assets - target NWC. Thus the two ratios correspond to operating current liabilities of 32% and 30% of revenue. In this implementation, the change represents less operating-liability financing at the same operating asset intensity; it does not separately forecast additional inventory or slower collections.

The formulas are:

```text
NWC balance = NWC / revenue ratio × annual revenue
Annual change in NWC = closing NWC - opening NWC
FCFF = EBIT - operating cash tax + D&A - capex - annual change in NWC
```

The annual cash-flow calculation uses the change in the balance, not the entire closing balance every year. On a generic $100 revenue example, 12% means $12 of NWC and 14% means $14; those are balance levels, not separate annual expense charges. A higher positive NWC balance means more corporate funds remain committed to operations, after operating-liability financing, rather than available as unrestricted cash.

Baseline saved forecast, USD billions:

| Year | Revenue | NWC balance at 12% | Annual NWC increase | FCFF |
| --- | --- | --- | --- | --- |
| 2027 | 68.845 | 8.261 | 0.761 | 3.688 |
| 2028 | 75.355 | 9.043 | 0.781 | 7.016 |
| 2029 | 81.298 | 9.756 | 0.713 | 10.426 |
| 2030 | 86.994 | 10.439 | 0.684 | 13.113 |
| 2031 | 91.893 | 11.027 | 0.588 | 15.391 |

The 2026E revenue base is 62.500 and target NWC is 7.500. The same ratio also applies to the modeled H2 2026 bridge, so elapsed-period estimated cash and the remaining 2026 stub recalculate. This is more than an isolated year-2031 balance-sheet adjustment.

Terminal FCFF uses NOPAT × (1 - g / terminal ROIC). Growth and ROIC govern total terminal reinvestment; the NWC ratio changes its split between working capital and implied capex. Do not automatically extrapolate any explicit-year FCFF effect into terminal FCFF without checking this convention.

The saved base reference is $24.99/share, with an October 19, 2026 comparison price of $92.03 and a watch/defer action. Those are baseline facts, not results of this changed-input test. The initiation rule requires both a margin of safety and operating evidence, so an output movement and a recommendation change are different questions.

For the prediction, the human supplies expected directions for annual FCFF and value/share, an expected decision effect, and a short reason. No exact dollar estimate is necessary. This document intentionally does not fill those prediction fields or provide a sentence to submit as the human's own answer.

Source: canonical inputs.json and outputs/results.json base case, valuation date October 19, 2026. Model assumptions are estimates, not issuer guidance.
