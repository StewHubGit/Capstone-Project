**AI announcement:** I used OpenAI Codex for implementation, calculation checks, evidence organization and drafting. Purdue GenAI Studio performed an in-system qualitative review. Two responses were rejected; a third passed citation/schema checks. I reviewed its findings, rejected or qualified unsupported claims, and retained BLOCK.

**Ownership statement:** The analysis and the decision are mine; education, not investment advice.

# Video 2 — Technical walkthrough

**Recording draft; maximum 10:00.** Face on camera. Speak both opening statements. Sam has adopted the defer/$0/revise decision. Show this root README and a terminal in the capstone folder.

“A clean user starts the application with `python app.py` and opens the local URL. The numerical application uses the Python standard library; it needs no external package or API key. The optional Purdue inference requires the user's local API key. Missing AI access leaves its gate closed while preserving the numerical review.”

**Run startup; show the live app.**

“The frozen case is historical. The review date is October 22; the price and valuation are October 19; the ETF sample ends September 30 and was acquired October 22. December 9 is the capstone preparation date, not a relabeled market-data date.”

**Show:** `engine.py::evaluate`, preserved `components/intel/model.py`, `data/prices.csv`.

“The original FCFF engine reconciles financial statements, models spending and working capital, discounts cash flows and translates enterprise value into diluted equity value. I reuse its source rather than copying rounded numbers into a new model. Values are USD per share; corporate statements and shares are in billions, so those units cancel once.

“The integration takes the low-case value, divides it by the comparison price and computes a nonnegative endpoint-loss fraction. The proposed loss budget divided by that fraction determines a conditional ceiling. The system also applies the satellite and issuer caps. That ceiling is distinct from the admitted position. Admission additionally requires dated shared data, price attractiveness, approved universe/policy, execution evidence, reserve and an independently reviewed AI dossier.

“The baseline low/base/high values are $7.16, $24.99 and $40.97. The conditional ceiling is about 0.54%; admitted capital is zero.”

**Demonstrate:** add 0.05 to annual capex/revenue and recalculate. Show `validation/cross_component_results.json`; reset.

“This disclosed AI-assisted test raises capex by five percentage points each forecast year. Valuation falls, endpoint downside rises and the conditional ceiling tightens. The actual position stays zero because other gates still fail. This checks the end-to-end connection; it does not prove the operating forecast.

“Now set comparison price to eighteen dollars. The valuation threshold passes, while universe approval and execution do not. This is the cross-component contradiction: an attractive valuation is insufficient for portfolio admission. Set the shared input to Missing and the process gate also closes. Saved numerical diagnostics remain visible; they are not evidence that a missing live input exists.”

**Show:** AI prompt, actual run if completed, `validate_review` and human review.

“AI interprets narrative evidence. It cannot write arbitrary commands, invent source IDs or return an investment APPROVE verdict. Exact quotations must occur in the supplied text. Synthetic guard tests verify those controls. Exact quotations can still support a bad inference, so the human disposition remains necessary. Changing the prompt or run invalidates its hash-linked review.”

**Run/show:** `python tools/check_capstone.py`; `validation/cold_run.json`.

“Tests reproduce prior outputs and check propagation, interface failures, budget arithmetic and actual HTTP operation. The fresh-copy cold run creates an empty environment and runs the README commands. It is labeled automated; a stranger's independent run is recorded separately.”

**Insert after genuine completion:** show pre-run GitHub prediction commit, immutable first result and human reconciliation. Explain old/new values and units, prediction versus observation and any divergence. Do not substitute the disclosed capex or eighteen-dollar demonstrations.

“The remaining limitation is financial validity. These checks establish what the software does. They do not establish future returns, an enforceable maximum loss or committee approval.”

**Source-checked revision cue:** Lead with every modeled case valuing Intel below the saved price: 3.68× base and 2.25× high, with roughly 55%–92% scenario-implied price downside. This is not a guarantee of realized losses. The reverse DCF already exists: 79.7% terminal EBIT margin versus 50% gross margin, retaining 3% growth/12% ROIC (25% of terminal NOPAT reinvested). The offering is included; capex guidance is unreconciled and rebuild is required for current use. Only the 6.33% after-cost estimate misses 6.50%; gross 6.58% exceeds it. Use “about 0.54%” and specify capex percentage points OF REVENUE. S9 means the unresolved 10% calendar-year loss rule.

## December 10 status cue — review before recording

Actual Purdue review and Sam's qualified BLOCK disposition are recorded. The changed-input prediction was published before the run; result and reconciliation are published. Show `validation/LOCKED_CHANGED_INPUT_RECORD.md` and its immutable commits. Disclose that Codex displayed the saved results before Sam wrote the reconciliation; do not claim the entire reconciliation was AI-off. Use the baseline $24.99 / about 0.54% / $0 for the frozen app; the separate experiment is $25.294534 / 0.543833% / $0. Independent human cold review, actual recordings/transcripts and final submission remain pending. Earlier placeholder cues in this script are superseded by this status. Personal reflection is for Sam to supply.
