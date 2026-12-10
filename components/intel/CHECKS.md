# Verification record

Executed 2026-10-19T22:06:13-04:00 with Python 3.14.7; standard library only.

| Test | Result | Evidence |
| --- | --- | --- |
| Filing base revenue deliberately changed | PASS: refused invalid model | 2025 gross profit: 18.475000000 != 18.375000000; gap 0.100000000 |
| Forecast cash deliberately corrupted | PASS: refused invalid model | 2027 balance sheet: 226.374646250 != 226.364646250; gap 0.010000000 |
| Cash-flow line deliberately corrupted | PASS: refused invalid model | 2027 cash flow to BS cash: 46.293296250 != 46.283296250; gap 0.010000000 |
| Growth equals WACC | PASS: refused invalid model | Require 0 <= growth < WACC and growth < positive terminal ROIC |
| Financing invariance | PASS | FCFF unchanged by zero debt repayment in all five years |
| Reverse DCF solve | PASS | Reproduces observed price; required margin exceeds gross margin and is flagged infeasible |
| Downside stress | PASS | Signed losses retained; minimum cash funded with visible borrowing |
| Minority bridge | PASS | Doubling NCI value reduces parent value by one original minority claim |
| Week 6 terminal-return challenge | PASS | 6% ROIC doubles reinvestment, lowers value, and leaves explicit cash-flow PV unchanged |

## Primary-source numeric audit

Each entry reads the saved source table, selects the stated numeric column, converts millions to billions (prices and EPS stay in dollars), and compares with the input file. All historical statement subtotals and restricted-cash bridges are also reconciled in the engine. Narrative share/escrow/offering terms have separate locators in SOURCES.md.

| Source table file | Exact row label | Numeric column | Input value | Status |
| --- | --- | --- | --- | --- |
| intel_2025_10k.tables.txt | Net revenue | 1 | 52.853 | PASS |
| intel_2025_10k.tables.txt | Cost of sales | 1 | 34.478 | PASS |
| intel_2025_10k.tables.txt | Gross profit | 1 | 18.375 | PASS |
| intel_2025_10k.tables.txt | Research and development | 1 | 13.774 | PASS |
| intel_2025_10k.tables.txt | Marketing, general, and administrative | 1 | 4.624 | PASS |
| intel_2025_10k.tables.txt | Restructuring and other charges | 1 | 2.191 | PASS |
| intel_2025_10k.tables.txt | Operating income (loss) | 1 | -2.214 | PASS |
| intel_2025_10k.tables.txt | Gains (losses) on equity investments, net | 1 | 0.514 | PASS |
| intel_2025_10k.tables.txt | Interest and other, net | 1 | 3.257 | PASS |
| intel_2025_10k.tables.txt | Income (loss) before taxes | 1 | 1.557 | PASS |
| intel_2025_10k.tables.txt | Provision for (benefit from) taxes | 1 | 1.531 | PASS |
| intel_2025_10k.tables.txt | Net income (loss) | 1 | 0.026 | PASS |
| intel_2025_10k.tables.txt | Less: net income (loss) attributable to non-controlling interests | 1 | 0.293 | PASS |
| intel_2025_10k.tables.txt | Net income (loss) attributable to Intel | 1 | -0.267 | PASS |
| intel_2025_10k.tables.txt | Depreciation | 1 | 10.757 | PASS |
| intel_2025_10k.tables.txt | Amortization of intangibles | 1 | 0.949 | PASS |
| intel_2025_10k.tables.txt | Net cash provided by (used for) operating activities | 1 | 9.697 | PASS |
| intel_2025_10k.tables.txt | Net cash provided by (used for) investing activities | 1 | -14.821 | PASS |
| intel_2025_10k.tables.txt | Net cash provided by (used for) financing activities | 1 | 11.587 | PASS |
| intel_2025_10k.tables.txt | Cash and cash equivalents, beginning of period | 1 | 8.249 | PASS |
| intel_2025_10k.tables.txt | Cash, cash equivalents, and restricted cash, end of period | 1 | 14.712 | PASS |
| intel_2025_10k.tables.txt | Cash and cash equivalents | 1 | 14.265 | PASS |
| intel_2025_10k.tables.txt | Short-term investments | 1 | 23.151 | PASS |
| intel_2025_10k.tables.txt | Accounts receivable, net | 1 | 3.839 | PASS |
| intel_2025_10k.tables.txt | Inventories | 1 | 11.618 | PASS |
| intel_2025_10k.tables.txt | Other current assets | 1 | 10.815 | PASS |
| intel_2025_10k.tables.txt | Property, plant and equipment, net | 1 | 105.414 | PASS |
| intel_2025_10k.tables.txt | Equity investments | 1 | 8.512 | PASS |
| intel_2025_10k.tables.txt | Goodwill | 1 | 23.912 | PASS |
| intel_2025_10k.tables.txt | Identified intangible assets, net | 1 | 2.772 | PASS |
| intel_2025_10k.tables.txt | Other long-term assets | 1 | 7.131 | PASS |
| intel_2025_10k.tables.txt | Total assets | 1 | 211.429 | PASS |
| intel_2025_10k.tables.txt | Accounts payable | 1 | 9.882 | PASS |
| intel_2025_10k.tables.txt | Accrued compensation and benefits | 1 | 3.99 | PASS |
| intel_2025_10k.tables.txt | Short-term debt | 1 | 2.499 | PASS |
| intel_2025_10k.tables.txt | Income taxes payable | 1 | 0.604 | PASS |
| intel_2025_10k.tables.txt | Other accrued liabilities | 1 | 14.6 | PASS |
| intel_2025_10k.tables.txt | Debt | 1 | 44.086 | PASS |
| intel_2025_10k.tables.txt | Other long-term liabilities | 1 | 9.408 | PASS |
| intel_2025_10k.tables.txt | Non-controlling interests | 1 | 12.079 | PASS |
| intel_2025_10k.tables.txt | Total Intel stockholders' equity | 1 | 114.281 | PASS |
| intel_2025_10k.tables.txt | Additions to property, plant and equipment | 1 | -14.646 | PASS |
| intel_2025_10k.tables.txt | Additions to property, plant and equipment | 1 | -3.026 | PASS |
| intel_2025_10k.tables.txt | Interest expense | 1 | -1.091 | PASS |
| intel_2025_10k.tables.txt | Finance lease payments | 7 | 0.133 | PASS |
| intel_q2_2026.tables.txt | Cash and cash equivalents | 1 | 12.874 | PASS |
| intel_q2_2026.tables.txt | Short-term investments | 1 | 16.853 | PASS |
| intel_q2_2026.tables.txt | Accounts receivable, net | 1 | 4.033 | PASS |
| intel_q2_2026.tables.txt | Inventories | 1 | 12.492 | PASS |
| intel_q2_2026.tables.txt | Other current assets | 1 | 10.961 | PASS |
| intel_q2_2026.tables.txt | Equity investments | 1 | 8.41 | PASS |
| intel_q2_2026.tables.txt | Goodwill | 1 | 20.465 | PASS |
| intel_q2_2026.tables.txt | Identified intangible assets, net | 1 | 2.545 | PASS |
| intel_q2_2026.tables.txt | Other long-term assets | 1 | 8.065 | PASS |
| intel_q2_2026.tables.txt | Total assets | 1 | 202.439 | PASS |
| intel_q2_2026.tables.txt | Accounts payable | 1 | 8.756 | PASS |
| intel_q2_2026.tables.txt | Accrued compensation and benefits | 1 | 3.748 | PASS |
| intel_q2_2026.tables.txt | Short-term debt | 1 | 1.988 | PASS |
| intel_q2_2026.tables.txt | Other accrued liabilities | 1 | 21.178 | PASS |
| intel_q2_2026.tables.txt | Debt | 1 | 48.549 | PASS |
| intel_q2_2026.tables.txt | Other long-term liabilities | 1 | 15.077 | PASS |
| intel_q2_2026.tables.txt | Non-controlling interests | 1 | 15.601 | PASS |
| intel_q2_2026.tables.txt | Total Intel stockholders' equity | 1 | 87.542 | PASS |
| intel_q2_2026.tables.txt | Property, plant, and equipment, net of accumulated depreciation of $ 109,918 ( $ 106,464 as of December 27, 2025) | 1 | 105.741 | PASS |
| intel_q2_2026.tables.txt | Net revenue | 3 | 29.705 | PASS |
| intel_q2_2026.tables.txt | Operating income (loss) | 3 | -1.34 | PASS |
| intel_q2_2026.tables.txt | Restructuring and other charges | 3 | 4.24 | PASS |
| intel_q2_2026.tables.txt | Net income (loss) | 3 | -15.129 | PASS |
| intel_q2_2026.tables.txt | Net revenue | 4 | 25.526 | PASS |
| intel_q2_2026.tables.txt | Depreciation | 1 | 5.891 | PASS |
| intel_q2_2026.tables.txt | Amortization of intangibles | 1 | 0.469 | PASS |
| intel_q2_2026.tables.txt | Net cash provided by (used for) operating activities | 1 | 8.102 | PASS |
| intel_q2_2026.tables.txt | Net cash provided by (used for) investing activities | 1 | -0.669 | PASS |
| intel_q2_2026.tables.txt | Net cash provided by (used for) financing activities | 1 | -8.548 | PASS |
| intel_q2_2026.tables.txt | Cash, cash equivalents, and restricted cash, beginning of period | 1 | 14.712 | PASS |
| intel_q2_2026.tables.txt | Cash, cash equivalents, and restricted cash, end of period 1 | 1 | 13.597 | PASS |
| intel_q2_2026.tables.txt | Mark-to-market (gains) losses on Escrowed Shares | 1 | 13.619 | PASS |
| amd_2025_10k.tables.txt | Net revenue | 1 | 34.639 | PASS |
| amd_q2_2026.tables.txt | Net revenue | 3 | 21.789 | PASS |
| amd_q2_2026.tables.txt | Net revenue | 4 | 15.123 | PASS |
| amd_2025_10k.tables.txt | Earnings from continuing operations - diluted | 1 | 2.61 | PASS |
| amd_q2_2026.tables.txt | Diluted earnings from continuing operations | 3 | 2.22 | PASS |
| amd_q2_2026.tables.txt | Diluted earnings from continuing operations | 4 | 0.91 | PASS |
| amd_q2_2026.tables.txt | Diluted | 1 | 1.659 | PASS |
| amd_q2_2026.tables.txt | Basic | 1 | 1.632 | PASS |
| intc_prices.tables.txt | Oct 19, 2026 | 4 | 92.03 | PASS |
| amd_prices.tables.txt | Oct 19, 2026 | 4 | 538.05 | PASS |

Source snapshot hashes: [manifest](evidence/manifest.json). Saved results contain input/engine hashes. This verifies arithmetic, provenance and failure behavior; it does not validate forecasts. Weeks 5–6 challenge authorship and assigned-partner credit are documented in ASSUMPTIONS.md under the clarified course instructions.
