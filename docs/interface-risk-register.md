# Interface-risk register

| Interface | Convention and risk | Control / disposition |
| --- | --- | --- |
| Entity/security | INTC common stock; ETF sleeve VT is not INTC | Separate identifiers and outputs; no company score applied as ETF return |
| Dates | Price/valuation Oct 19; ETF endpoint Sep 30/acquired Oct 22; historical review Oct 22; prepared Dec 9 | Require review after acquisition and price age <=7 calendar days; December review with old price withholds |
| Currency | USD only | Reject EUR or incompatible comparison metadata |
| Units | Corporate statements/shares billions; price USD/share; weights decimals; costs bp | Divide equity billions by share billions once; reject percent-weight label and weights >1 |
| Frequency/horizon | Five-year DCF plus stub vs monthly ETF estimates | Endpoint stress only; no DCF gap annualization or aggregate expected return |
| Price basis | INTC unadjusted dated common close; ETFs adjusted monthly prices | Preserve distinctions; no splicing stock close into adjusted ETF history |
| Scenario | Low/base/high conditional paths, no probabilities | Scenario loss not VaR or guarantee; disclose total-loss exposure separately |
| Weights | 65% SGOV; 35% equity; any admitted INTC replaces VT | Caps apply before admission; reserve and full investment checked; turnover/liquidity remain unresolved |
| Versions | Reused models/data copied unchanged | Hash checks against local copy provenance and frozen result reproduction |
| AI source/meaning | Analyst forecast is not company observation; case rule is not approval | Exact quotes plus human semantic disposition; stale prompt/run hashes withhold |

**December 9 review disposition:** Capex-guidance reconciliation is an unresolved model-risk exception and explicit admission gate; rebuild is already required for current use. Owner decision adopted; actual Purdue/AI-off/video evidence remains pending.
