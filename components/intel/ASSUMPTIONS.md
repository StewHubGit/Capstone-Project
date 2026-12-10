# Assumption and challenge register

Prepared October 19, 2026. **Register author: Codex AI audit, prepared for Sam Stewart.** Prior numerical paths were replaced where necessary for FCFF compliance. No entry below claims to be a past partner conversation. Every independent scalar and scenario driver in inputs.json is listed. Inputs are analyst judgments unless explicitly identified as contractual terms. Evidence is a change criterion, not a claim that the criterion has already been met.

## Scalar decisions

| Driver | Value | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| tax | 0.25 | Normalized cash taxes; loss refunds excluded | A 25% marginal rate can differ from jurisdictional cash taxes | Cash-tax guidance, NOL usability and taxable-income geography |
| risk_free | 0.045 | Capital-market assumption retained from earlier DCF exercise; not a verified Treasury quote | 4.5% may misstate the dated USD discount base | Dated maturity-matched Treasury yield and valuation redate |
| beta | 1.3 | Analyst 1.3 systematic-risk estimate | Historical or sector beta may not reflect turnaround execution risk | Relevered primary peer beta study with stated window and leverage |
| erp | 0.05 | Analyst 5% USD equity risk premium | Required equity compensation could rise | Dated consistent implied ERP estimate and risk regime |
| cost_debt | 0.06 | 6% marginal funding judgment; also applied to forecast opening debt | Net historical interest understates full funding cost; stressed debt may cost more | New bond pricing, credit spreads and capitalized-interest reconciliation |
| equity_weight | 0.85 | 85% target capital structure, not market-value weights | Target weights may be unattainable or too debt-heavy/light | Funding plan and sustainable capitalization |
| debt_weight | 0.15 | 15% target financing weight | Debt capacity may fall during losses | Leverage, ratings and funding access |
| terminal_growth | 0.03 | 3% nominal perpetual growth assumption | Growth cannot outrun long-run market demand indefinitely | Mature demand growth and share durability |
| terminal_roic | 0.12 | 12% steady-state incremental return; reinvestment = NOPAT × g / ROIC | Foundry may never earn the assumed return | Sustained mature cash returns on invested capital; test 6-15% |
| minimum_operating_cash | 5.0 | 5bn reserve deducted from liquidity; explicit borrowing fills shortfalls | 5bn may be inadequate for foundry cyclicality; borrowing may be unavailable | Required liquidity, commitments, covenant and committed-facility evidence |
| investment_haircut | 0.25 | 25% discount to 8.410 June strategic investment book | Illiquid stakes may realize less or more; tax leakage uncertain | Recent arm-length marks, ownership rights and realizable after-tax sales |
| nci_value_multiplier | 1.0 | 1× estimated valuation-date NCI book as fair-value proxy | Minority factory/subsidiary claim is not necessarily worth book | Payout contracts, project debt, subsidiary prices and independent NCI valuation |
| nci_income_share | 0.1 | 10% of forward consolidated NI allocated to NCI; both equity accounts roll | Different subsidiaries can have losses and profit-sharing rights | Segment subsidiary earnings and minority contract allocations |
| finance_lease_claim_proxy | 0.133 | 0.133bn undiscounted remaining finance-lease payments from K25 Note 19 used as an existing-claim reserve; October amount is an estimate | Lease commitments changed during 2026; payment outflows are not liability balances | Actual current/noncurrent finance-lease liability and prepaid-capacity treatment |
| annual_debt_repayment | 2.0 | 2bn annual repayment, plus 1bn H2; financing only | Debt schedule or refinancing can force different cash needs | Maturities, refinancing commitments and debt covenants |
| operating_ca_ratio | 0.44 | 44% of annual revenue for aggregate operating current assets | Tax/other current assets may not move with sales | AR days, inventories, tax receivables and other-asset schedules |
| nwc_ratio | 0.12 | 12% of sales for noncash operating NWC; operating CL derived from CA minus NWC | Aggregate target can hide vendor, payroll or incentive timing | Separate AR/inventory/AP days and deferred liability detail |
| base_2026_revenue | 62.5 | 62.5bn full-year estimate; 29.705 H1 actual plus 32.795 H2 estimate | Requires H2 demand and supply continuation; no Q3 actual yet | Q3 release and revised guidance |
| base_2026_ccpg | 35.0 | 35bn client/network-related product base; H1 CCPG actual 16.604 | Client demand may be inventory replenishment or pricing rather than durable units | Unit demand, ASPs, supply and channel inventory |
| base_2026_dcai | 24.0 | 24bn server/AI product base; H1 actual 11.314 | Server price/mix strength may reverse | Server units, ASPs, hyperscaler orders and competitive share |
| base_2026_external_foundry | 1.0 | 1bn external Foundry base; H1 actual 0.467 | Altera reclassification can masquerade as new demand | External revenue by source and contracted non-Altera shipments |
| base_2026_other | 2.5 | 2.5bn net other/reconciliation revenue; excludes Altera consolidation | Mobileye/other business mix and eliminations are uncertain | Recast other-segment and consolidation bridge |
| h2_ebit_margin | 0.135 | 13.5% H2 margin estimate; discrete H1 charges normalized separately | Normalized H1 margin is only about 9.8%; H2 recovery may be optimistic | Reported gross margin, recurring opex and factory cost/yield data |
| h2_gross_margin | 0.43 | 43% H2 gross margin estimate | Outsourced mix and early-node costs may prevent recovery | Q3 gross margin and normalized manufacturing charges |
| h2_da_ratio | 0.18 | 18% of H2 revenue for D&A | Assets, useful lives and depreciation schedules may differ | Depreciation, amortization, useful-life changes and asset retirements |
| h2_capex_ratio | 0.23 | 23% of H2 revenue, gross economic additions | Committed factory spend can exceed ratio assumptions | Gross capex, noncash additions, vendor balances and customer commitments |
| annual_intangible_amortization | 0.4 | 0.4bn each year; reduces other long-term assets | A simplified schedule may not match asset-specific lives | Intangible amortization schedule, retirements and acquisitions |
| h2_intangible_amortization | 0.469 | 0.469bn H2; judgment equal to H1 0.469 amortization | Amortization need not be even within the year | Updated amortization schedule |
| conditional_warrant_shares | 0.241 | 0.241bn contractual maximum in Q26; only control-loss stress | A control event also changes business scope and ownership claims | Actual transaction, net-share/cash settlement election |
| conditional_warrant_strike | 20.0 | $20 contractual strike, Q26 Note 4 | Gross exercise with cash is only one settlement method | Actual settlement terms |
| initiate_margin_of_safety | 0.25 | 25% discount to revised base value before an initiation review | Price alone is insufficient; uncertainty may require more | Two quarters of execution and acceptable underwriting downside |

## Causal operating paths

Values are ordered 2027, 2028, 2029, 2030, 2031. Growth, margins, D&A and capex ratios are decimals; Foundry EBIT and net corporate cost are USD billions. Cases change demand, manufacturing recovery and spending together; they have no assigned probabilities. No separate total revenue growth or total EBIT margin overrides the segment forecast.

### ccpg_growth

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.0, 0.01, 0.02, 0.02, 0.02] | Client volumes and price/mix recover gradually | Share loss or inventory rebuilding makes growth transitory | Client units/ASPs, channel stock and product launches |
| base | [0.04, 0.04, 0.03, 0.03, 0.02] | Client volumes and price/mix recover gradually | Share loss or inventory rebuilding makes growth transitory | Client units/ASPs, channel stock and product launches |
| high | [0.07, 0.06, 0.05, 0.04, 0.03] | Client volumes and price/mix recover gradually | Share loss or inventory rebuilding makes growth transitory | Client units/ASPs, channel stock and product launches |

### dcai_growth

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.06, 0.06, 0.05, 0.05, 0.04] | Server demand, pricing and product availability determine growth | Competition and price normalization can overwhelm demand | Server units/ASPs, customer concentration and repeat orders |
| base | [0.18, 0.15, 0.12, 0.1, 0.08] | Server demand, pricing and product availability determine growth | Competition and price normalization can overwhelm demand | Server units/ASPs, customer concentration and repeat orders |
| high | [0.25, 0.22, 0.18, 0.14, 0.1] | Server demand, pricing and product availability determine growth | Competition and price normalization can overwhelm demand | Server units/ASPs, customer concentration and repeat orders |

### external_growth

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.15, 0.2, 0.2, 0.15, 0.1] | New external demand grows from a 1bn base | An Altera reclassification is not a new customer win | Committed incremental non-Altera revenue and capacity utilization |
| base | [0.5, 0.45, 0.35, 0.25, 0.2] | New external demand grows from a 1bn base | An Altera reclassification is not a new customer win | Committed incremental non-Altera revenue and capacity utilization |
| high | [0.8, 0.7, 0.6, 0.4, 0.3] | New external demand grows from a 1bn base | An Altera reclassification is not a new customer win | Committed incremental non-Altera revenue and capacity utilization |

### other_growth

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.02, 0.02, 0.02, 0.02, 0.02] | Net other businesses grow without acquisitions | Disposals and mix could break a simple growth path | Subsidiary revenue and elimination schedules |
| base | [0.05, 0.05, 0.05, 0.05, 0.05] | Net other businesses grow without acquisitions | Disposals and mix could break a simple growth path | Subsidiary revenue and elimination schedules |
| high | [0.07, 0.07, 0.06, 0.05, 0.05] | Net other businesses grow without acquisitions | Disposals and mix could break a simple growth path | Subsidiary revenue and elimination schedules |

### ccpg_margin

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.25, 0.25, 0.26, 0.26, 0.27] | Product EBIT margin includes manufacturing transfer charges and recurring costs | Higher advanced-node/outsource cost can erase operating leverage | Recurring client gross profit, product cost and R&D |
| base | [0.28, 0.285, 0.29, 0.295, 0.3] | Product EBIT margin includes manufacturing transfer charges and recurring costs | Higher advanced-node/outsource cost can erase operating leverage | Recurring client gross profit, product cost and R&D |
| high | [0.3, 0.31, 0.32, 0.33, 0.33] | Product EBIT margin includes manufacturing transfer charges and recurring costs | Higher advanced-node/outsource cost can erase operating leverage | Recurring client gross profit, product cost and R&D |

### dcai_margin

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.28, 0.28, 0.29, 0.3, 0.3] | Server mix, pricing and scale improve segment margins | Price competition and higher die/package costs may offset scale | Server segment EBIT, cost per product and sustainable pricing |
| base | [0.35, 0.36, 0.37, 0.38, 0.38] | Server mix, pricing and scale improve segment margins | Price competition and higher die/package costs may offset scale | Server segment EBIT, cost per product and sustainable pricing |
| high | [0.38, 0.4, 0.42, 0.43, 0.43] | Server mix, pricing and scale improve segment margins | Price competition and higher die/package costs may offset scale | Server segment EBIT, cost per product and sustainable pricing |

### foundry_ebit

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [-8.0, -7.0, -6.0, -5.0, -4.0] | Net manufacturing losses recover with yields/utilization; all internal transfer sales eliminated from revenue | Rapid loss reduction and eventual profits are not established by external revenue alone | Node yields, utilization, incremental external commitments and recurring factory EBIT |
| base | [-6.0, -4.0, -2.0, -1.0, 0.0] | Net manufacturing losses recover with yields/utilization; all internal transfer sales eliminated from revenue | Rapid loss reduction and eventual profits are not established by external revenue alone | Node yields, utilization, incremental external commitments and recurring factory EBIT |
| high | [-4.0, -1.0, 1.0, 3.0, 4.0] | Net manufacturing losses recover with yields/utilization; all internal transfer sales eliminated from revenue | Rapid loss reduction and eventual profits are not established by external revenue alone | Node yields, utilization, incremental external commitments and recurring factory EBIT |

### net_corporate_cost

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [4.8, 4.8, 4.8, 4.8, 4.8] | Net corporate, other segment earnings and intercompany profit eliminations; recurring SBC remains a cost | Treating this as net cost can obscure individual subsidiaries and eliminations | Full segment-to-consolidated EBIT reconciliation |
| base | [4.5, 4.6, 4.7, 4.8, 5.0] | Net corporate, other segment earnings and intercompany profit eliminations; recurring SBC remains a cost | Treating this as net cost can obscure individual subsidiaries and eliminations | Full segment-to-consolidated EBIT reconciliation |
| high | [4.5, 4.6, 4.8, 5.0, 5.2] | Net corporate, other segment earnings and intercompany profit eliminations; recurring SBC remains a cost | Treating this as net cost can obscure individual subsidiaries and eliminations | Full segment-to-consolidated EBIT reconciliation |

### gross_margin

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.38, 0.39, 0.4, 0.41, 0.42] | Presentation envelope for COGS; EBIT is driven by segment margins and factory losses | Gross profit must cover recurring operating costs; it is not an extra EBIT benefit | Gross margin, product mix and OPEX reconciliation |
| base | [0.43, 0.45, 0.47, 0.485, 0.5] | Presentation envelope for COGS; EBIT is driven by segment margins and factory losses | Gross profit must cover recurring operating costs; it is not an extra EBIT benefit | Gross margin, product mix and OPEX reconciliation |
| high | [0.45, 0.48, 0.5, 0.52, 0.53] | Presentation envelope for COGS; EBIT is driven by segment margins and factory losses | Gross profit must cover recurring operating costs; it is not an extra EBIT benefit | Gross margin, product mix and OPEX reconciliation |

### da_ratio

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.18, 0.18, 0.18, 0.17, 0.17] | D&A intensity declines gradually as installed asset base is utilized | Useful-life extensions can inflate accounting profit without cash improvement | Gross asset additions, depreciation lives, impairment and amortization |
| base | [0.18, 0.175, 0.17, 0.165, 0.16] | D&A intensity declines gradually as installed asset base is utilized | Useful-life extensions can inflate accounting profit without cash improvement | Gross asset additions, depreciation lives, impairment and amortization |
| high | [0.18, 0.175, 0.17, 0.165, 0.16] | D&A intensity declines gradually as installed asset base is utilized | Useful-life extensions can inflate accounting profit without cash improvement | Gross asset additions, depreciation lives, impairment and amortization |

### capex_ratio

| Case | Five-year values | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- | --- |
| low | [0.25, 0.24, 0.23, 0.22, 0.21] | Gross economic additions remain above D&A in forecast years; terminal reinvestment uses ROIC | Foundry capital needs may stay high even if external revenue disappoints | Gross spending, committed demand, project schedules and vendor financing |
| base | [0.22, 0.21, 0.2, 0.19, 0.18] | Gross economic additions remain above D&A in forecast years; terminal reinvestment uses ROIC | Foundry capital needs may stay high even if external revenue disappoints | Gross spending, committed demand, project schedules and vendor financing |
| high | [0.22, 0.21, 0.2, 0.19, 0.18] | Gross economic additions remain above D&A in forecast years; terminal reinvestment uses ROIC | Foundry capital needs may stay high even if external revenue disappoints | Gross spending, committed demand, project schedules and vendor financing |

## Additional architecture challenges

| Decision / value | Basis | Challenge | Evidence that changes it |
| --- | --- | --- | --- |
| Linear H2 timing, 182-day period | Full H2 estimated movement allocated by elapsed calendar days; offering already completed before valuation | No actual October BS and real cash generation is seasonal | Q3 filing and transaction settlement cash |
| 5.498105262bn prospective claims | June common + August offering + full escrow + 70m employee reserve | 70m aggregate exclusions do not isolate employee-only claims and may overlap contractual transactions; reserve is explicitly a conservative estimate | Updated cover-page shares, options/RSUs, treasury-method proceeds and escrow settlement |
| Future SBC addback = zero | Treat recurring future awards as cash-equivalent compensation within segment/corporate costs | Continued issuance without a compensation adjustment would cause extra dilution | Cash/equity compensation and net-share reconciliation |
| No new grants, partners, acquisitions, dividends or buybacks | Conservative closed-scope forecast; investments and NCI separated in bridge | Financing events can change cash, ownership and operating scope | Material filings and financing contracts |
| Net operating CL = operating CA minus NWC | Exposes the chosen NWC economics; checks reject negative CL | An accounting identity is not evidence of vendor/payroll behavior | Separate AR, inventory, AP, accrual and tax schedules |
| Year-end DCF; 365-day annual proxy after 2026 | Explicit remaining stub plus five full annual periods | Intel fiscal calendars can contain extra weeks; no midyear convention | Exact fiscal cash-flow seasonality and calendar |
| Minority fair value at book; investments at 75% book | Visible provisional bridge, no subsidiary double count | Claim valuation can dominate several dollars per share | Contractual rights, minority transactions, independent subsidiary values |

## Named audit responses

| Challenge | Audit author/date | Response / status | What remains |
| --- | --- | --- | --- |
| FCFE does not meet required enterprise FCFF architecture | Codex AI, October 19, 2026 | Rebuilt FCFF from operating statements; WACC and full claims bridge | Committee must defend return and funding assumptions |
| June opening BS cannot silently become January 2027 | Codex AI, October 19, 2026 | Added whole H2 forecast and elapsed/remaining valuation-date bridge | Q3 actual replaces the linear estimate |
| Cash, investments, NCI and escrow claims were incomplete | Codex AI, October 19, 2026 | Separated restricted/operating cash, investment haircut, minority proxy and diluted settlement claims | Actual claim fair values remain uncertain |
| Perpetual growth requires reinvestment | Codex AI, October 19, 2026 | Terminal FCFF uses NOPAT × (1 - g/ROIC) | Long-run ROIC needs evidence |
| Two historical peer P/E ratios do not validate Intel earnings | Codex AI, October 19, 2026 | Added consistent EV/sales; updated continuing-earnings P/E; Intel P/E remains NM | Qualified peer reference, not direct fair value |
| Downside must expose funding and alter the decision | Codex AI, October 19, 2026 | Delay plus capital stress retains negative FCFF and shows new debt; action becomes do not initiate | Borrowing availability and persistent low terminal returns |

## Weeks 5-6 fresh-eyes exercise — assigned partner Pete Meixner

Sam clarified that the course instructed the AI agent to generate its own questioned driver, challenge and response. **Assigned partner: Pete Meixner**, as supplied by Sam. The following content was generated by AI for that exercise on October 19, 2026; it is not quoted feedback from Pete and is not backdated to an undocumented lab meeting.

| Partner credit | Exercise / preparation date | Driver value | Challenge | Response and result | Evidence that changes it |
| --- | --- | --- | --- | --- | --- |
| Pete Meixner (assigned partner) | Week 5 exercise; generated October 19, 2026 | Gross capex / revenue: base 22%, 21%, 20%, 19%, 18% in 2027-2031 | Does the forecast assume Intel can reduce capital intensity while improving manufacturing competitiveness and expanding external Foundry demand? Test gross capex five percentage points higher in every year, keeping product demand, operating margins, D&A, WACC and the equity bridge fixed. | Accept the challenge. The Capex_overrun test raises the path to 27%, 26%, 25%, 24%, 23%. Value falls from $24.99 to $22.29 per diluted share. Keep the lower spending base path conditional on funded customer commitments and actual cash conversion; do not treat cost cutting alone as proof of sustainable free cash flow. This finite-period test still assumes terminal ROIC of 12%, so Week 6 separately challenges persistent capital inefficiency. Watch/defer is unchanged; the existing combined Foundry/funding stress changes the action to do not initiate. | Gross economic additions including vendor-financed spending; node yields and utilization; committed external customer volumes excluding Altera reclassification; and filings showing spending consistent with positive FCFF. Capex more than three percentage points above base triggers a model rebuild. |
| Pete Meixner (assigned partner) | Week 6 exercise; generated October 19, 2026 | Terminal incremental ROIC: 12%; terminal growth: 3%; base WACC: 10.025% | About 78% of base enterprise value comes from the terminal period. Why assume 12% incremental ROIC when Foundry is still recovering? Hold the five-year operating forecast, WACC and growth fixed, but test persistent terminal ROIC of 6% so growth requires twice as much reinvestment. | Accept the challenge and add Persistent_low_terminal_returns as an explicit stress. Required reinvestment rises from $4.588bn to $9.176bn, terminal FCFF falls from $13.764bn to $9.176bn, and value falls from $24.99 to $17.75 per diluted share. Retain 12% only as a conditional recovery assumption, not a demonstrated return. The lower-return test reinforces watch/defer and the need for evidence before initiating; do not average the two outputs or silently change terminal growth to preserve value. | Sustained after-tax operating returns on incremental invested capital measured on a consistent gross-capex, subsidy and minority-ownership basis; mature-node utilization and yields; and external contracts that support adequate returns after reinvestment. Failure to improve returns invalidates the 12% base terminal assumption. |
