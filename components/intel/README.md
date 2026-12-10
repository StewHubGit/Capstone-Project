# Intel Project 1 analysis

Start with [RESULTS.md](RESULTS.md) or open **report.html** directly. No installation, server, account or internet connection is needed to read results. Old labs and FCFE figures remain historical work and are superseded for this submission.

User: buy-side analysts and portfolio manager with **no existing Intel position**. Horizon: three to five years. Security: Intel Corporation Nasdaq **INTC common stock**. Valuation: **October 19, 2026 close**. Currency: USD. Statements, value and shares in billions; prices in dollars. Annual forecasts: 2027–2031, plus remaining-2026 stub. Prospective diluted claims differ from GAAP loss-period weighted-average shares.

Intel is eligible for operating-company enterprise-value/FCFF analysis. Exclusions: shorts, preferred/security-specific pricing, control premiums/synergies, capitalizing screening scores, and automatic method averaging. No position size is recommended. ABG and Meridian exercises are outside this Intel valuation.

## Read without running

- [Results/full base statements](RESULTS.md), also in report.html.
- [Numerical inputs](inputs.json), [source register](SOURCES.md), offline filings and market tables in evidence/.
- [Normalization](NORMALIZATION.md), [assumption challenges](ASSUMPTIONS.md), [verification](CHECKS.md), [readiness](READINESS.md).
- [Extended validation evidence](validation/VALIDATION.md), [fresh-environment cold run](validation/COLD_RUN.md), and [independently evidenced AI-output review](validation/AI_OUTPUT_REVIEW.md).
- outputs/results.json contains every case/stress statement, sensitivity, reverse DCF, bridge and input/engine hashes. outputs/*_statements.csv contain five-year plain-text statements.

## Run locally

Python 3.10+; standard library only. On this computer, from AIFinance2026:

```powershell
.\.venv\Scripts\python.exe .\Projects\Intel\Project1_Intel\model.py --export
.\.venv\Scripts\python.exe .\Projects\Intel\Project1_Intel\verify.py
```

On another computer:

```text
python Project1_Intel/model.py --export
python Project1_Intel/verify.py
python Project1_Intel/model.py --case low
python Project1_Intel/model.py --wacc 0.11 --growth 0.025
python Project1_Intel/model.py --price 80
```

Exploration overrides do not overwrite canonical output. --price changes only the displayed comparison. To redate or replace a fact, update the input and source metadata and rerun checks. A date outside H2 2026 fails until the timing bridge is rebuilt. Runtime never fetches quotes.

The engine raises on historical reconciliation, BS, CF, PP&E, intangibles, equity, working-capital and FCFF failures. Negative FCFF is retained. Minimum cash shortfalls require visible borrowing and subsequent interest; access to borrowing is a condition, not a committed facility. Verification includes source comparisons and deliberate corruptions. Run document_inputs.py, model.py --export, then verify.py to rebuild all generated documents/results.

## Interpretation and challenge exercise

Prices are sourced facts. WACC parameters, minority valuation, forecasts and terminal returns are estimates. The range is causal and conditional; arithmetic does not validate business outcomes.

**Weeks 5–6 challenge exercise is complete.** Sam clarified that the course instructed the AI agent to generate the questioned driver and response. Pete Meixner is the assigned partner, as supplied by Sam. [ASSUMPTIONS.md](ASSUMPTIONS.md) credits him in that role and identifies the challenges/responses as AI-generated on October 19, rather than quotations or an undocumented past meeting. Week 5 challenges gross capital spending; Week 6 challenges terminal ROIC. Both have calculated stress results and evidence that would change the assumptions. The structured records are in inputs.json and outputs/results.json. See [readiness](READINESS.md).

Earlier $23.68 used FCFE, 11% equity cost, 5.48bn shares and a June BS without a remaining-2026 bridge. Earlier $36.26 FCFF used a standalone cash-flow path and old bridge. Current work replaces both with pro-forma-driven FCFF, WACC, post-offering claims, elapsed cash/debt, restricted cash, investments, NCI and sustainable terminal reinvestment. Differences are methodological, not proof of forecasting accuracy.

## Additional validation and remaining human evidence

Run `python Project1_Intel/validation_suite.py` for the synthetic/captured training reconciliation, separate XBRL definition check, previously precommitted AI directional test, DCF boundaries/monotonicity/ownership bridge and peer checks. `python Project1_Intel/cold_run.py` creates a new offline venv and fresh source checkout, executes the full computational pipeline, compares results and records stdout/stderr, dates and hashes. It retains the fresh folder under tmp/ for inspection.

The published weekly-starter answer key has not yet been provided; ABG expected values come from the previously saved Lab 09 capture, and that provenance is qualified. The independent synthetic exact FCFF check passes but does not authenticate the course's published key.

The [human AI-off Locked Changed-Input Record](validation/LOCKED_CHANGED_INPUT_RECORD.md) is complete. Sam supplied the prediction verbatim and explicitly confirmed AI-off authorship after receiving the separately disclosed AI-assisted background. A timestamp/SHA256 seal preceded first execution of NWC/revenue 12% to 14%. Value moved from $24.98816 to $24.68179, within the predicted $24.50-$24.70 range; annual FCFF fell, terminal value stayed unchanged and watch/defer remained. First-run records are never overwritten; validation/cold runs replay them only after checking the seal and chronology. The file named human_prediction_pending.json is retained as the received pre-run snapshot, with completed status and actuals stored in human_changed_input_result.json. The original published training answer key is the remaining provenance item.
