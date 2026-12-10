**AI announcement:** I used OpenAI Codex for implementation, calculation checks, evidence organization and drafting. Purdue GenAI Studio performed an in-system qualitative review. Two responses were rejected; a third passed citation/schema checks. I reviewed its findings, rejected or qualified unsupported claims, and retained BLOCK.

**Ownership statement:** The analysis and the decision are mine; education, not investment advice.

# Intel × Meridian — Integrated Committee Desk

**Decision adopted by Sam; package not yet a complete submission.** Deadline supplied by Sam: **December 10, 2026, 11:59 p.m. Eastern Time**. Start with [START_HERE.md](START_HERE.md) for the remaining actions.

**Financial action:** defer the Intel addition; $0 live capital. Every modeled case values Intel below the saved $92.03 price; governance gates are additional safeguards. **System recommendation:** REVISE; defer decision use. This is a frozen historical research case, not a December trading recommendation.

## Start the Python web app

Prerequisite: Python 3.10 or newer. Extract or clone this folder's contents. Open a terminal in the folder containing `app.py` and this README. Run:

```console
python app.py
```

Open **http://127.0.0.1:8520** in a browser. No package installation, API key or network is needed for the numerical dashboard. If Python is named `python3`, use that. If port 8520 is busy, run `python app.py --port 8521` and open the printed address. Keep the terminal open; Ctrl+C stops the app.

Expected visible output: **base DCF $24.99; conditional weight ceiling 0.54%; admitted Intel capital $0; DEFER**. Change comparison price, capex/revenue, loss budget or cost, then click **Recalculate decision**. Change shared input availability to Missing to observe the admission stop. Reset returns to the frozen case. Explorations do not overwrite frozen results.

## What connects

Preserved Project 1 FCFF forecasts produce low/base/high values. The low value and the shared comparison price produce an endpoint loss fraction. The investment component divides a proposed portfolio loss budget by that fraction and applies concentration caps. This is a material numeric interface: capex changes pass through valuation into the position ceiling. Approved admission would replace part of VT; SGOV remains 65%.

The proposed 2% satellite ceiling, 0.50% endpoint-loss budget and 20% margin of safety are **new analyst policy assumptions**, not original case facts. The later Meridian app used four ETFs; expanding that implemented universe requires committee review. The original mandate itself does not categorically prohibit stocks. No turnover, liquidity, full loss-rule or prospective return approval is inferred.

## Read without running

[Executed visible output](results/RESULTS.md) · [JSON](results/visible_output.json) · [Decision memo](docs/decision-memo.md) · [Validation and AI use](docs/validation-and-ai-use.md) · [Launch draft](docs/launch-post.md) · [Manifest](SUBMISSION_MANIFEST.md) · [Source-checked refresh audit](validation/REFRESH_AUDIT.md).

```console
python engine.py
python tools/check_capstone.py
python tools/cold_run.py
```

These reproduce evidence and automated tests. They do not constitute human AI-off validation. An empty `requirements.txt` documents the standard-library environment. Python 3.14.7 is the initially tested interpreter; the declared 3.10 minimum has not been separately executed.

## AI component

**File/function:** `ai_review.py::run_purdue_review`; prompt: `build_review_prompt`; guard: `validate_review`; human gate: `reviewed_status`. The model interprets qualitative contradictions between valuation, mandate and proposed policy. Its decision effect is load-bearing: unresolved or unreviewed evidence blocks admission. It cannot change numbers or approve live capital.

Configure your Purdue account's key locally in the terminal (never commit it):

```powershell
$env:GENAI_API_KEY = 'your-private-key'
$env:GENAI_MODEL = 'model-id-from-your-account'
python ai_review.py --call
```

Or use the app's **Run Purdue evidence review** button after setting those variables before starting the server. [RCAC API guide](https://docs.rcac.purdue.edu/services/genai/api/) verified December 9, 2026. The endpoint is configured from that guide; account model availability must be checked. `.env.example` shows names; `.env` files are not automatically loaded. Read [the AI protocol](ai/PROTOCOL.md) for actual failure/manual fallback and independent disposition. With no key configured the numerical app works and the AI gate remains closed.

## Reuse and dates

`components/intel/` preserves Project 1 source, inputs, sources and historical evidence. `components/portfolio.py`, `data/prices.csv` and the fund-price receipts reuse Project 2. [Copy hashes](evidence/reuse_provenance.json) demonstrate reuse. Original component READMEs describe historical work; **this root README controls capstone startup**. Older predictions and videos do not automatically satisfy new capstone evidence.

Historical review date October 22, 2026: INTC price and valuation October 19; ETF sample endpoint September 30, acquired October 22. Forecasts are 2027–2031 plus the 2026 stub. The capstone assembled December 9. The dated case does not claim current price freshness or an out-of-sample strategy.

Reversal requires a rebuilt dated valuation/price packet, price at or below the revised review threshold (currently $19.99), independently substantiated execution evidence, committee-approved universe/policy, reviewed AI dossier and resolved portfolio implementation rules. Missing inputs, unsupported source claims or interface errors stop admission. No current full portfolio return estimate is available.

## December 10 delivery update

The prediction-before-run chronology and published result/reconciliation are verified. [Locked record and assistance disclosure](validation/LOCKED_CHANGED_INPUT_RECORD.md). The reconciliation followed AI display of saved results; do not call the whole exercise AI-off. Public repository files were readable anonymously; named instructional-team access is a separate check. For the remaining human steps, read [START_HERE.md](START_HERE.md) and `MORNING_HANDOFF.txt`.
