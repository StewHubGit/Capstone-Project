"""Write the source-checked, valuation-first revision after Sam's decision adoption."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MEMO='''**AI announcement:** I used OpenAI Codex for implementation, calculation checks, evidence organization and drafting. Purdue GenAI Studio is the configured in-system qualitative reviewer; its completed run and human disposition remain pending.

**Ownership statement:** The analysis and the decision are mine; education, not investment advice.

# Decision memo — defer Intel; revise the system

**To:** Meridian investment committee. **Decision owner:** Sam Stewart; decision adopted December 9, 2026. **Evidence boundary:** frozen October 22 research review, October 19 price/valuation; December 9 refresh audit is separate. USD; corporate statements/shares in billions; prices per share.

**Defer the Intel addition; commit $0 live. REVISE the system and DEFER decision use.** Valuation is the primary reason: every modeled case values Intel below the saved **$92.03** price. Low/base/high values of **$7.16 / $24.99 / $40.97** imply roughly **92% / 73% / 55%** price downside within those scenarios. Price is **3.68× base** and **2.25× high**. Reaching the proposed **$19.99** entry-review threshold requires approximately a **78%** fall. These are conditional model comparisons, not guaranteed or realized losses. Governance gates are additional safeguards. [Executed diagnostics](../validation/valuation_diagnostics.json).

**What might the market see that the model misses?** The existing reverse DCF reproduces $92.03 only by adding **53.9 percentage points** to each annual base EBIT margin, ending at **79.7% EBIT margin**, versus the fixed **50% gross margin**. It holds revenue, capex, working capital, WACC and the equity bridge fixed. Terminal growth of **3%** and ROIC of **12%** require reinvestment equal to **25% of terminal NOPAT**. The margin-only solution is economically inconsistent with those constraints; it is not a feasible forecast or unique explanation of price. Different revenue, business mix, capital returns or discount rates could support a different valuation. The gap therefore challenges model completeness as well as price. [Preserved reverse DCF](../components/intel/RESULTS.md).

**Refresh/rebuild is already required for current use.** The August offering is included: **0.2421bn shares** and **$22.62bn estimated net proceeds**; prospective diluted claims total **5.4981bn**, not a period-weighted EPS denominator. Do not add the offering twice. However, the base capex/revenue path declines from **22% to 18%** in 2027–2031; 2027 capex is **$15.15bn**. This has not been reconciled to the spending outlook. Preserve the October values as historical diagnostics; do not relabel them current fair values. The later earnings outlook strengthens the need to rebuild and reassess execution evidence. [Source-checked refresh audit](../validation/REFRESH_AUDIT.md).

The corporate-to-investment interface converts low-case value relative to price into **92.22% endpoint downside**. A proposed **0.50% portfolio endpoint-loss budget** implies a conditional stock ceiling of **about 0.54%**, before admission gates. Actual admitted weight is **0%**. This is neither one-year VaR nor a maximum possible loss. The original mandate’s **S9** means no calendar-year loss greater than 10%; its measurement and breach response remain unspecified. The implemented four-ETF universe needs explicit expansion review; the original mandate does not categorically ban stocks.

Meridian’s historical arithmetic estimate is **6.58% gross**, above the **6.50% planning proxy**, but **6.33% after assumed 25 bp additional annual costs**, below it. Neither establishes realized rolling five-year CPI+4 performance. No Intel return history/covariance supports a combined annual return or volatility estimate. Retain 65% SGOV / 35% VT as a research baseline only; this is not live approval.

**Conditions for reconsideration:** rebuild the dated operating/capex/financing packet; meet the revised price threshold; independently substantiate cash conversion and two consecutive quarters of execution evidence; approve the expanded universe and policy; resolve portfolio implementation rules; complete reviewed AI evidence and genuine precommitted validation. A low price alone is insufficient. Stop/rebuild on missing sources, stale prices, unsupported financing/claims or capex more than **three percentage points of revenue above the supported base capex/revenue path**. The unreconciled spending outlook already activates review. Automated reproduction passes; forecasting validity, current valuation and submission completeness remain unestablished.
'''
if __name__=='__main__':
    (ROOT/'docs/decision-memo.md').write_text(MEMO,encoding='utf-8')
