"""Prepare reviewable capstone drafts from executed results; never assert human work."""
from pathlib import Path
import csv
import json
import sys
import textwrap
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from engine import ROOT, evaluate, export

ANNOUNCE = '''**AI announcement:** I used OpenAI Codex for implementation, calculation checks, evidence organization and drafting. Purdue GenAI Studio is the configured in-system qualitative reviewer; its completed run and human disposition are pending.

**Ownership statement — draft for Sam to review and adopt:** “The analysis and the decision are mine; education, not investment advice.”'''

def write(name, body, announce=False):
    path = ROOT/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text((ANNOUNCE+'\n\n' if announce else '')+textwrap.dedent(body).strip()+'\n',encoding='utf-8')

def main():
    if (ROOT/'evidence/owner_decision.json').exists():
        raise SystemExit('Reviewed documents exist. Preserve the owner revision; edit the current files directly instead of regenerating initial drafts.')
    r = evaluate()
    export(r)
    low, base, high = [r['values_per_share'][k] for k in ['low','base','high']]
    cap = r['maximum_conditional_weight']
    threshold = r['entry_review_threshold']
    write('README.md',f'''
    # Intel × Meridian — Integrated Committee Desk

    **Review draft; not yet a complete submission.** Deadline supplied by Sam: **December 10, 2026, 11:59 p.m. Eastern Time**. Start with [START_HERE.md](START_HERE.md) for the remaining actions.

    **Financial action:** defer the Intel addition; $0 live capital. **System recommendation:** REVISE; defer decision use. This is a frozen historical research case, not a December trading recommendation.

    ## Start the Python web app

    Prerequisite: Python 3.10 or newer. Extract or clone this folder's contents. Open a terminal in the folder containing `app.py` and this README. Run:

    ```console
    python app.py
    ```

    Open **http://127.0.0.1:8520** in a browser. No package installation, API key or network is needed for the numerical dashboard. If Python is named `python3`, use that. If port 8520 is busy, run `python app.py --port 8521` and open the printed address. Keep the terminal open; Ctrl+C stops the app.

    Expected visible output: **base DCF ${base:.2f}; conditional weight ceiling {cap:.2%}; admitted Intel capital $0; DEFER**. Change comparison price, capex/revenue, loss budget or cost, then click **Recalculate decision**. Change shared input availability to Missing to observe the admission stop. Reset returns to the frozen case. Explorations do not overwrite frozen results.

    ## What connects

    Preserved Project 1 FCFF forecasts produce low/base/high values. The low value and the shared comparison price produce an endpoint loss fraction. The investment component divides a proposed portfolio loss budget by that fraction and applies concentration caps. This is a material numeric interface: capex changes pass through valuation into the position ceiling. Approved admission would replace part of VT; SGOV remains 65%.

    The proposed 2% satellite ceiling, 0.50% endpoint-loss budget and 20% margin of safety are **new analyst policy assumptions**, not original case facts. The later Meridian app used four ETFs; expanding that implemented universe requires committee review. The original mandate itself does not categorically prohibit stocks. No turnover, liquidity, full loss-rule or prospective return approval is inferred.

    ## Read without running

    [Executed visible output](results/RESULTS.md) · [JSON](results/visible_output.json) · [Decision memo](docs/decision-memo.md) · [Validation and AI use](docs/validation-and-ai-use.md) · [Launch draft](docs/launch-post.md) · [Manifest](SUBMISSION_MANIFEST.md).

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

    Reversal requires a rebuilt dated valuation/price packet, price at or below the revised review threshold (currently ${threshold:.2f}), independently substantiated execution evidence, committee-approved universe/policy, reviewed AI dossier and resolved portfolio implementation rules. Missing inputs, unsupported source claims or interface errors stop admission. No current full portfolio return estimate is available.
    ''',True)
    write('docs/decision-memo.md',f'''
    # Decision memo — Intel addition to Meridian

    **To:** Meridian investment committee, with corporate research and portfolio-risk reviewers. **Purpose:** decide whether Intel merits a satellite research allocation and whether this integrated system is fit for decision use. Historical review October 22, 2026; prepared December 9. USD; prices per share; corporate statements/shares in billions.

    **Action:** defer the Intel addition and commit **$0 live**. Retain 65% SGOV / 35% VT only as the frozen research baseline; this does not approve that baseline for live use. **Committee ask:** **REVISE the system; DEFER decision use** until the evidence and implementation conditions below are satisfied.

    The reused Project 1 engine gives conditional low/base/high equity values of **${low:.2f} / ${base:.2f} / ${high:.2f}**, against the saved **$92.03** October 19 close. A proposed 20% margin of safety implies an entry-review threshold of **${threshold:.2f}**. These values depend on operating recovery, capital intensity, financing, minority claims and sustainable terminal reinvestment. They are model outputs, not observed fair values or scenario probabilities. [Source register](../components/intel/SOURCES.md); [executed result](../results/visible_output.json).

    The integration turns the low-case value into **{r['scenario_loss_fraction']:.2%}** endpoint downside relative to price. A proposed **0.50%** total-portfolio endpoint-loss budget implies a maximum conditional Intel weight of **{cap:.4%}**, below the proposed 2% satellite ceiling and existing 8% nonexempt issuer cap. The actual admitted weight is **0%** because price, execution, universe-expansion and AI-review gates remain unsatisfied. Any admitted shadow sleeve would replace VT, leaving the reserve unchanged. This endpoint loss is not one-year VaR, a maximum possible loss or proof of compliance with S9's unresolved calendar-year loss rule.

    Project 2's historical arithmetic estimate remains **6.58% gross / 6.33% after assumed 25 bp annual costs**, below the **6.50% planning proxy**. This is not a realized rolling five-year CPI+4 result. The ETF period ends September 30 and was acquired October 22. No Intel return series/covariance is supplied, so the system withholds a combined annual return or volatility forecast. Adding an attractive DCF spread to ETF returns would mix horizons and overstate evidence.

    The original mandate permits some corporate securities; the later implemented universe contains four ETFs. Approval of an Intel expansion, policy assumptions, liquidity, turnover, financing access and loss-rule response remains a committee task. The AI reviewer interprets qualitative evidence conflicts and supplies cited challenges; code checks quotation/schema and a human must verify meaning. A model-generated approval cannot authorize capital.

    **Reversal conditions:** refresh the dated packet; price must be at or below the revised threshold; demonstrate supported positive cash conversion and two consecutive quarters of execution evidence; approve the research-universe expansion and risk policy; resolve portfolio rules; complete independent AI review and genuine changed-input validation. A favorable price alone is insufficient. Stop/rebuild on missing sources, stale prices, unsupported dilution/financing assumptions or capex more than three points above the supported base path.

    **Limits and current evidence:** automated reproduction and cross-component tests pass; they establish software behavior, not forecasting accuracy. No prospective return, guaranteed loss bound, current December price, independent human cold review, completed Purdue inference or capstone pre-run GitHub record is claimed. Videos and publication are pending. The appropriate committee response is revision before decision use.
    ''',True)
    write('docs/validation-and-ai-use.md',f'''
    # Validation and AI-use record

    **Status:** numerical integration executed; human/API/delivery requirements remain open. [Frozen output](../results/visible_output.json) is authoritative for material numbers. Historical review 2026-10-22; prepared 2026-12-09. Deadline: 2026-12-10 23:59 Eastern, supplied by Sam.

    ## Sources and conventions

    [Intel source register](../components/intel/SOURCES.md) and [input source metadata](../components/intel/inputs.json) retain filing dates, locators and saved evidence. Statements and shares use USD billions; per-share prices use USD. Valuation/price date: 2026-10-19. Forecast period: remaining-2026 stub plus 2027–2031. Corporate fiscal dates differ from filing/availability dates; those fields are preserved rather than relabeled as current facts.

    [ETF source receipts](../evidence/fund_prices_sources/sources.json) and [prices](../data/prices.csv): 61 monthly adjusted prices, 60 simple returns, 2021-09-30 through 2026-09-30, acquired 2026-10-22. Mean ×12 is an arithmetic annualized estimate; covariance ×12 is a sample scaling assumption. Distribution/fund-expense adjustments are embedded; 25 bp additional annual cost is an assumption. The 6.50% hurdle uses assumed CPI 2.50% +4 points, not observed rolling CPI. Retrospective adjusted prices cannot establish point-in-time investability.

    ## Executed checks and dispositions

    Run `python tools/check_capstone.py`; [machine results](../validation/automated_checks.json). Tests compare all three corporate values and ETF means against preserved outputs, check exact copy hashes, units/currency/dates/nonfinite inputs, reserve failure, budget arithmetic, missing shared input, HTTP operation and AI guards.

    **End-to-end disclosed AI-assisted stress:** capex/revenue +5 percentage points in every forecast year → lower low/base valuations → higher endpoint loss → lower maximum portfolio weight; actual admitted capital stays $0. [Expected/actual results](../validation/cross_component_results.json). This is **not** a fresh human AI-off test. The separate contradiction test sets comparison price to $18: the valuation threshold passes while universe approval remains false, so no position is admitted. Missing shared-price availability also closes the admission gate.

    **Cold run:** [automated fresh-checkout record](../validation/cold_run.json), generated by `python tools/cold_run.py`, records environment, commands, time and first failure. It uses an empty venv without installed packages and starts the real HTTP app. A human stranger's README-only run remains pending. Development's first integration failure was a wrong reused function name (`estimates_from_csv`); inspection corrected it to `estimate_from_csv` before validation. No failed financial claim is converted into a pass by software success.

    ## Material AI uses and dispositions

    | Use | Tool/model/version exposed | Interaction date | Check/disposition |
    | --- | --- | --- | --- |
    | Capstone integration, controls, documentation and tests | OpenAI Codex; session described as GPT-6-based; exact deployed model/build not exposed | 2026-12-09 | Executed reproduction, source hashes and cross-component tests; Sam must review judgment and drafts |
    | Mandate interpretation | OpenAI Codex, same session | 2026-12-09 | Initial wording implied stocks were banned. Original Lab 13 explicitly includes corporate stocks/bonds and an 8% cap. Corrected to review of an expansion beyond the later four-ETF implementation. See [AI correction](../validation/AI_CHALLENGE.md) |
    | Qualitative in-system contradiction review | Purdue GenAI Studio API; requested model logged per attempt, actual returned model retained when exposed | Pending | No GENAI_API_KEY configured in initial session; recorded NOT ATTEMPTED, not API failure or completion |
    | Synthetic adverse-output guard checks | Hand-constructed fixtures produced by Codex; not captured model hallucinations | 2026-12-09 | Invented quote, APPROVE verdict, extra command and unknown source rejected; semantic correctness still needs a person |

    Load-bearing function: `ai_review.py::run_purdue_review`. The exact prompt is [saved](../ai/exact_prompt.txt); source excerpts are labeled analyst conclusions/case/proposed policy. The model interprets cross-document meaning the numerical engine cannot establish. `validate_review` restricts schema, verdict and exact quotations. `reviewed_status` requires prompt/run hashes and a named independent human disposition. BLOCK or missing review withholds admission; REVIEW only opens human review. No calculation or source is silently changed.

    Actual Purdue or admissible fallback output, a substantive challenge/correction and independent disposition must be appended before claiming requirement completion. Missing credentials do not establish an actual failed API attempt. [Protocol](../ai/PROTOCOL.md).

    ## Locked Changed-Input Record — PENDING

    [Required record and instructions](../validation/LOCKED_CHANGED_INPUT_RECORD.md). No capstone AI-off prediction is authored by Codex. Prior component records remain historical; their local seals/combined publication do not prove a capstone prediction committed to GitHub before the run.

    Required sequence: Sam closes AI; independently selects a genuinely unrun one-input change; writes old/new values and units, finance/portfolio/action predictions, causal interface and as-of boundary; publishes that unchanged record at an immutable GitHub commit; then runs `tools/run_locked_change.py --commit-url ...`. The runner checks the exact published bytes before calculating and refuses to overwrite the first result. Sam reconciles expected/actual directions, explains any divergence and states decision/reversal. Publish result later. GitHub access must work for the verifier.

    ## Limitations and failure budget

    [Evidence graph](evidence-graph.csv); [interface register](interface-risk-register.md); [exactly three failure slots](failure-budget.md). Remaining risks include terminal assumptions, financing/claims, frozen-date staleness, annual-versus-endpoint measurement, uncertain costs, unobserved implementation rules and semantic AI error. No estimated stock alpha, correlation, one-year risk or five-year mandate success is manufactured. Scope freezes at the linked engines and this admission decision; no new optimizer, live feed or autonomous trade execution.
    ''',True)
    write('ai/PROTOCOL.md','''
    # Purdue review and admissible manual fallback

    Endpoint and API-key instructions: https://docs.rcac.purdue.edu/services/genai/api/ (read 2026-12-09). API keys stay in the local process environment. Default requested model `gpt-oss:120b` follows the guide's example; verify availability in your own account.

    1. Read `exact_prompt.txt`. It contains the entire request and labeled frozen source excerpts.
    2. Set GENAI_API_KEY and your available GENAI_MODEL in the terminal. Run `python ai_review.py --call` (or the app button). `ai/runs/` saves timestamp, prompt, hash, request model, exposed response model/ID, raw output and guard disposition. No key is saved. Transport errors save a status without secret response bodies.
    3. Inspect the response against each quoted local source and the policy. An exact quote alone does not prove a correct interpretation. Challenge at least one material finding; preserve first output, challenge prompt, response/correction and your final disposition. A structural rejection must be followed by a substantive reviewed output, not merely a claim that the guard worked.
    4. Create `ai/human_review.json` from the example only after YOU independently verify the inference. Supply actual run filename, SHA256 of that run, name, review date and disposition. Keep `human_verified_quotes_and_interpretation` false until true. This is not a sign-off Codex may invent. Any BLOCK finding keeps admission withheld even after review.

    If an ACTUAL API attempt fails, retain that run. Use the identical saved prompt through the documented manual route and paste the unedited output into a text file. Import with:

    ```console
    python ai_review.py --import-output ai/manual-output.txt --model ACTUAL-EXPOSED-MODEL --failure-record ai/runs/ACTUAL-FAILURE.json
    ```

    The importer rejects missing-credential records as proof of API failure. Record actual interaction date/model, any exposed version, how you obtained the pasted output and your validation. No access route reduces the standard. Initial no-key record is NOT ATTEMPTED; no live model output is represented as completed.
    ''')
    write('ai/human_review.example.json',json.dumps({'run_file':'','run_sha256':'','reviewer':'','reviewed_utc':'','human_verified_quotes_and_interpretation':False,'disposition':''},indent=2))
    write('validation/AI_CHALLENGE.md','''
    # Actual AI interpretation correction — 2026-12-09

    Actor: OpenAI Codex in the capstone-building session; exact deployed model/build not exposed. This is a real drafting correction, separate from the still-pending Purdue component inference.

    Initial AI claim: “Meridian's original universe contains ETFs, so an Intel position needs a separately approved mandate amendment.” This risked implying the original mandate prohibited individual stocks.

    Evidence that resisted the claim: `evidence/original_meridian_mandate.md` includes Acme corporate stocks and bonds; S6 aggregates one company's securities under an 8% limit. The original mandate therefore does not establish a categorical stock prohibition. The later four-ETF implementation is narrower than the original mandate.

    Correction: qualify the condition as committee approval of expansion beyond the IMPLEMENTED four-ETF universe and the new proposed satellite policy. Do not attribute a ban or required legal amendment to the original case. Keep the config approval flag false because there is no documented approval of THIS proposed expansion. The legacy key name `mandate_amendment_approved` means that explicit project-policy approval, not a claim about the original case text.

    Decision effect: defer remains appropriate because price and execution evidence also fail. The correction removes an unsupported reason rather than manufacturing agreement. Independent human review of this disposition is pending.

    Automated adverse fixtures additionally reject invented quotes and unauthorized APPROVE verdicts. Those fixtures are constructed tests, not evidence that a live model produced the error.
    ''')
    write('validation/LOCKED_CHANGED_INPUT_RECORD.md','''
    # Locked Changed-Input Record — pending human work

    No capstone AI-off prediction or first result has been created. Keep this status until the required sequence actually happens.

    1. Read the disclosed test changes in `automated_checks.json` and `cross_component_results.json`. Those are already run and cannot be portrayed as fresh AI-off discoveries.
    2. Close AI. Independently choose a genuinely unrun single input and write `validation/locked_prediction.json` using the blank example. Include old/new values, units, expected finance direction, expected portfolio direction, expected action, causal interface, source/as-of boundary and your UTC timestamp. Do not ask AI to choose or predict it.
    3. Publish that exact prediction to GitHub. Save its FULL immutable commit URL. Publishing a prediction together with the result afterward is not precommitment.
    4. Only then run, from the repository root:

    ```console
    python tools/run_locked_change.py --commit-url https://github.com/OWNER/REPO/commit/FULL40CHARACTERSHA
    ```

    The command verifies published prediction bytes first, then calculates. It requires a reachable raw GitHub file and will not overwrite `locked_first_result.json`. If publication is private/inaccessible, resolve access before the first run; a local seal alone is not the required GitHub chronology.
    5. Reconcile predicted/observed directions in a dated addendum. If they diverge, identify the first failed assumption, sign, unit, date or interface; preserve the original prediction. State action holds/changes/evidence insufficient, one material number and a reversal condition. Commit the first result and reconciliation after the prediction commit.

    Required final fields: author; written UTC; pre-run commit URL; old/new/unit; expected finance/portfolio/action; command; first result path/UTC; actual directions; numerical differences; decision effect; divergence diagnosis if needed; source/as-of check; reversal condition; result commit URL.
    ''')
    write('validation/locked_prediction.example.json',json.dumps({k:v for k,v in [
        ('human_author',''),('written_utc',''),('ai_closed_while_predicting',False),('input_name',''),
        ('old_value',None),('new_value',None),('units',''),('expected_finance_direction',''),
        ('expected_portfolio_direction',''),('expected_action',''),('reason_and_interface',''),('as_of_state','')]},indent=2))
    write('docs/failure-budget.md','''
    # Exactly three decision-relevant failure-budget slots

    | Slot | Failure and consequence | Detection / response | Proposed owner / reversal |
    | --- | --- | --- | --- |
    | 1 — Source/interface integrity | Missing, stale, future-dated, unit/currency-mismatched shared price changes both valuation comparison and sizing | Reject malformed units/nonfinite values; dates/availability close admission; preserve source hashes | Sam, subject to acceptance; reopen only with reconciled dated packet |
    | 2 — Finance/model validity | Terminal recovery, spending, claims or endpoint-risk interpretation overstates room for a position | Capex propagation stress; low/base/high disclosure; full-loss caveat; withhold combined return | Sam/committee; revised source-supported assumptions and approved policy required |
    | 3 — Judgment/delivery integrity | AI invents interpretation, a script is called a transcript, or precommit/access evidence is missing | Exact-quote/schema guard plus independent review; immutable pre-run GitHub check; logged-out video/access/receipt check | Sam; resolve actual inference, chronology and publication before claiming completion |
    ''')
    write('docs/interface-risk-register.md','''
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
    ''')
    fields=['claim_id','decision_use','component','input_source','as_of_date','convention','calculation_or_output','validation_test','test_result','owner','reversal_trigger']
    rows=[
      ['C1','Entry review threshold','corporate','components/intel/inputs.json; SOURCES.md','2026-10-19','USD/share; prospective diluted claims',f'base {base:.8f}; entry {threshold:.8f}','reproduce all low/base/high values','PASS arithmetic; forecasting unestablished','Sam pending review','refresh operating/financing inputs or price'],
      ['C2','Conditional position ceiling','integration','low DCF and shared dated price; config.json','historical review 2026-10-22','decimal endpoint loss; no annualization',f'cap {cap:.10f}','capex +.05 lowers value and weight; budget bound','PASS automated propagation','Sam/committee pending','changed loss budget or revised low case'],
      ['C3','Defer stock admission','investment','original mandate and later four-ETF implementation; proposed policy','2026-12-09 policy proposal','not a categorical stock ban','0 admitted USD','price 18 passes threshold but approval fails','PASS withheld; policy approval absent','Committee','documented universe/policy approval and execution evidence'],
      ['C4','Do not claim target success','investment','data/prices.csv; fund receipt JSON','2026-09-30 endpoint; acquired 2026-10-22','annual arithmetic mean; assumed extra costs','6.58% gross; 6.33% after 25bp; hurdle 6.50%','reproduce prior mean; cost deduction','PASS calculation; target claim not established','Sam','prospective net five-year CPI evidence'],
      ['C5','Stop on shared-data failure','integration','config price metadata/availability','historical review 2026-10-22','USD; decimal; price age calendar days','admission withheld','missing/stale/future/unit probes','PASS automatic control','Sam','valid dated source and reconciled units'],
      ['C6','Withhold unsupported AI inference','AI','ai/exact_prompt.txt; ai_review.py','2026-12-09','exact quotations plus semantic human review','review pending; no AI authorization','invented quote and approval rejected','PASS synthetic guard; actual Purdue inference PENDING','Sam','actual inference independently challenged and reviewed']]
    with (ROOT/'docs/evidence-graph.csv').open('w',encoding='utf-8',newline='') as file:
        w=csv.writer(file);w.writerow(fields);w.writerows(rows)
    write('docs/development-checkpoints.md','''
    # Development evidence — two retrospective checkpoints, not invented earlier commits

    | Checkpoint | Preserved evidence | What changed and why |
    | --- | --- | --- |
    | A — prior component systems | `components/intel/` Project 1; `evidence/meridian_frozen_result.json`; original mandate and source receipts | Corporate output had no portfolio sizing; ETF allocation had no individual-company valuation. A result from each was insufficient to justify a joint decision. These are prior files, not newly dated Edition A/B submissions. |
    | B — capstone integration, 2026-12-09 | `engine.py`; executed JSON; cross-component test; copy hashes | Pass low-case value through shared price into budget-constrained weight. Retain zero admission and correct the stock-ban inference. Withhold combined return and current-trade claims because their evidence is absent. |

    Human reflection is pending: what Sam understands now, which assumption resisted correction, where AI expanded judgment or avoided thinking, and what decision/evidence would change next. These are prompts, not experiences Codex can claim on Sam's behalf. The lecture requested at least two checkpoints; this table preserves genuine artifacts without fabricating historical dates or commits. The capstone instructions say Editions A/B themselves are not submitted.
    ''')
    write('START_HERE.md',f'''
    # Capstone workbench — start here

    **Due December 10, 2026 at 11:59 p.m. Eastern.** This folder is an isolated capstone draft; earlier projects were preserved.

    From this folder: `python app.py`; open http://127.0.0.1:8520. From the course workspace: `.\\.venv\\Scripts\\python.exe Projects/Capstone/app.py`.

    Ready for review: connected runnable app, frozen visible output, memo, validation draft, approximately 800-word launch draft, evidence graph, interface register, three-slot failure budget, automated tests, cold-run tool, Purdue adapter, human precommit tool, three capstone recording scripts and a provisional fourteen-row manifest.

    ## Sam's remaining work in priority order

    1. **Review/adopt the actual decision and disclosures.** Choose whether this Intel–Meridian integration represents the capstone you want. Current draft action is $0 Intel/live; committee asks revise/defer. No first-person reflection or personal ownership has been fabricated.
    2. **Complete actual in-system AI evidence.** Configure Purdue locally, run the saved prompt, challenge a substantive finding and independently record disposition. Initial access status is no key / NOT ATTEMPTED. [Protocol](ai/PROTOCOL.md). Never paste a key into chat or a committed file.
    3. **Complete genuine AI-off validation.** Close AI, independently write a fresh prediction, commit it to GitHub BEFORE the run, then run and reconcile. [Protocol](validation/LOCKED_CHANGED_INPUT_RECORD.md). Do not reuse disclosed automated probes as fresh evidence.
    4. **Have another person cold-run the root README**, locate the dashboard and trace a memo claim to a dated source. Save first failure/response, even if the response is a limitation. Automated cold run is separately labeled.
    5. **Record three capstone-specific videos**, face on camera. Video 3 opens with this system already running live. Scripts in `videos/` are drafts, not transcripts. Verify final durations against 6/10/8-minute caps, correct actual transcripts and enable YouTube transcripts. Old Project 2 links are not relabeled as capstone videos.
    6. **Publish the repository and fill real links** in `delivery.json`, then run `python tools/prepare_delivery.py`. The provisional manifest has fourteen rows because Week 16 explicitly says fourteen; the exact course student-checklist row definitions were not supplied, so do not claim it is the official template.
    7. Review `Brightspace_Attachments/`: attach the SAME finalized Markdown memo, validation and launch draft plus manifest; submit actual repository/YouTube links. Verify team access, logged-out video playback and captions. Open and save the first successful Brightspace receipt; never overwrite it. No submission or receipt is claimed by this build.

    ## Evidence boundaries

    Frozen case price is $92.03 (Oct 19), base value ${base:.2f}, conditional cap {cap:.4%}, admitted capital $0. This is not a current December trade recommendation. Date mismatches, missing inputs, policy permission and model uncertainty remain visible. An automated test pass is not an investment approval.
    ''')
    write('delivery.json',json.dumps({'repository_url':None,'ref':'main','deadline_et':'2026-12-10T23:59:00-05:00','ownership_confirmed':False,'videos':[{'number':n,'youtube_url':None,'duration_seconds':None,'face_on_camera_verified':False,'logged_out_playback_verified':False,'transcripts_enabled_and_corrected':False,'transcript_path':f'videos/transcripts/transcript-video-{n}.txt'} for n in [1,2,3]],'github_access_verified':False,'brightspace_receipt_saved':False},indent=2)) if not (ROOT/'delivery.json').exists() else None
    print('Core documents built')

if __name__ == '__main__':
    main()
