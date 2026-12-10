"""Generate submission prose and recording drafts, never fabricated transcripts."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.build_docs import write
from engine import ROOT, evaluate

def main():
    if (ROOT/'evidence/owner_decision.json').exists():
        raise SystemExit('Owner-reviewed revision exists. Edit current communication files directly; do not regenerate initial drafts.')
    r=evaluate()
    write('docs/launch-post.md','''
    # A valuation is not yet a portfolio decision

    A company model can look complete while leaving the investment decision unresolved. A portfolio can pass a set of numerical screens while relying on a weak corporate story. My capstone brings those two problems into one committee desk: what would have to be true before Intel could enter a Meridian research portfolio, and should the committee trust the system making that recommendation?

    The current answer is cautious: defer the Intel addition, commit zero live capital, revise the system and defer its use for decisions. That result is the product's central output. A useful analytical tool needs to make refusal as legible as an attractive scenario.

    The starting point was existing coursework. Project 1 supplied an Intel valuation engine with linked operating forecasts, financing effects, cash-flow reconciliation and an equity bridge. Project 2 supplied Meridian's portfolio work, including saved ETF data, return calculations, mandate interpretation and a failed after-cost planning hurdle. The capstone preserves those components and connects them through a specific interface rather than replacing them with another unrelated application.

    In the frozen historical case, Intel's saved October 19 price is $92.03. The conditional low, base and high valuations are approximately $7.16, $24.99 and $40.97 per share. A proposed twenty-percent margin of safety puts the entry-review threshold near $19.99. These are dated research inputs and model outputs. The application was assembled in December; it does not present the October packet as a current trading signal.

    The corporate result becomes a portfolio control. The low-case value relative to the comparison price implies about 92.22 percent endpoint downside. Dividing a proposed half-percent total-portfolio loss budget by that downside produces a conditional position ceiling near 0.54 percent. The system also applies a proposed two-percent satellite cap and the case's eight-percent nonexempt issuer limit. The admitted position remains zero because the evidence and approval gates are not satisfied.

    That calculation has a boundary. Endpoint downside is not a one-year loss distribution, a guaranteed maximum loss or proof that Meridian's calendar-year loss concern has been solved. A stock can lose its full invested weight. The proposed risk budget and satellite cap are analyst policy assumptions for committee review; they are not facts supplied by the original case.

    AI supports a different part of the work. Codex helped implement the integration, challenge interfaces, reproduce figures and draft explanations. The in-system Purdue reviewer is designed to interpret qualitative tensions among the valuation narrative, original mandate and proposed policy. It must return exact source quotations and explain how the tension affects admission. Code checks the response structure and quotations; a person must verify the inference. An absent, blocked or unreviewed dossier cannot authorize an allocation. Actual Purdue inference and independent disposition remain pending in this draft.

    The evidence audit already corrected an AI-assisted interpretation. Calling the original mandate an ETF-only mandate was too strong: it includes examples of corporate securities and an issuer concentration rule. The four-ETF restriction belonged to the later implementation. The revised explanation therefore asks the committee to approve expansion of that implemented universe and the proposed satellite policy without inventing a categorical stock ban.

    Testing also makes the connection observable. A disclosed capex stress raises spending relative to revenue across the forecast. Corporate value falls, modeled downside increases and the portfolio position ceiling tightens. A separate hypothetical lower-price test clears the valuation threshold while leaving policy and execution gates closed. Removing shared-input availability blocks admission. These are automated demonstrations, not substitutes for a fresh human-authored prediction committed to GitHub before its run.

    Another boundary concerns returns. Meridian's historical annualized arithmetic estimate is 6.58 percent before an assumed additional twenty-five basis points of costs and 6.33 percent afterward, below the 6.50 percent planning proxy. A multiyear DCF price gap cannot simply be added to that annual ETF estimate. Without an Intel return history and covariance, the system withholds the combined return and volatility claim.

    The web app starts with Python alone and exposes the assumptions, gates and visible output. Reused files retain their source metadata and hashes. The package includes a decision memo, evidence graph, interface register, three-slot failure budget and validation record. Remaining work is explicit: personal review, actual AI evidence, fresh AI-off validation, independent cold review, accessible repository and videos, and a verified submission receipt.

    The decision can change. A refreshed dated packet, sufficiently attractive price, supported execution and cash conversion, approved policy and reconciled portfolio controls could justify another committee review. Until then, the strongest claim is that the system makes its reasons for deferral inspectable. That is the standard I want this draft to earn before anyone relies on its conclusions.
    ''',True)
    write('videos/README.md','''
    # Capstone recording guides

    These are scripts and screen cues, NOT actual transcripts or completed videos. Review first-person claims before reading them. Finish actual AI and Locked Changed-Input evidence before claiming those requirements in a recording.

    | Video | Evidence job | Maximum | File |
    | --- | --- | --- | --- |
    | 1 | Development, human judgment, material AI use and correction | 6:00 | `VIDEO_1_BUILD_WITH_AI.md` |
    | 2 | Reproducibility, interfaces, calculations and tests | 10:00 | `VIDEO_2_TECHNICAL.md` |
    | 3 | Committee action, conditions, limits and system approval ask; opens on live app | 8:00 | `VIDEO_3_COMMITTEE.md` |

    Show your face on camera throughout as required. Display the relevant app/evidence beside the camera view. Use actual elapsed times after recording; target shorter than the maximum. Do not invent exact timestamp indices before the final edit.

    Upload three YouTube links, Unlisted or Public, never Private. Correct and enable transcripts; attach actual matching transcripts under `videos/transcripts/transcript-video-N.txt`. No transcript files have been fabricated from scripts. Confirm logged-out access, duration, substantive finance terms, source dates and every material number. Fill `delivery.json`, then regenerate delivery files.

    Video 3's first frame must already show the app running. Say both required announcements while the live screen is visible. Demonstrate an input and reset; a static screenshot alone is not the live opening.
    ''')
    write('videos/VIDEO_1_BUILD_WITH_AI.md','''
    # Video 1 — How the system developed with AI

    **Recording draft; maximum 6:00.** Face on camera. The two opening statements above must be spoken after Sam adopts them. Current status disclosures must match the final package; do not imply a pending Purdue run or precommit is complete.

    **Show:** `docs/development-checkpoints.md`, then the app's connection diagram.

    “My starting point was two separate pieces of coursework. The Intel project explained operating drivers, capital spending, cash conversion and an equity valuation. The Meridian project explained portfolio constraints and ETF estimates. Neither by itself answered whether a company should be admitted to a specific portfolio.

    “I reused both. The capstone passes low-case company value and a dated comparison price into a portfolio sizing control. The distinction I can now explain is between estimating a company's value and having enough evidence and permission to own it in a mandate. A numerical valuation pass is only one gate.

    “Codex helped write the integration and checks, organize sources and draft the documents. The generative component inside the system is separate: the Purdue evidence reviewer interprets conflicts among narrative evidence and policy. Its output must cite exact supplied text. Code can check quotations and response shape, but it cannot establish whether the interpretation is financially sound. That requires my review.”

    **Show:** `validation/AI_CHALLENGE.md` beside the original mandate.

    “One AI-assisted statement needed correction. The earlier wording treated Meridian as if its original mandate banned stocks. The original case includes corporate securities and an issuer cap. The four-ETF universe came from the later implementation. The corrected claim asks for review of an expansion beyond that implemented universe and the new satellite policy. It does not invent an original stock prohibition.

    “The project also refuses a tempting shortcut. A DCF price gap is not an annual expected return. I do not add that gap to the ETF return estimate, and I do not report a combined volatility without the missing stock history and covariance.”

    **Insert only after completion:** show the actual Purdue run, one substantive challenged finding, the independent disposition and resulting decision effect. Name the exposed tool/model and interaction date; state any version that was not exposed. Distinguish that real inference from synthetic guard fixtures.

    **Human reflection — write your own brief answer before recording:** Which assumption did you protect too long? Where did AI expand judgment or let you avoid thinking? What did you merely make look finished? Do not read an invented experience.

    “The current recommendation is to defer the Intel addition and revise the system before decision use. The strongest work here is the evidence boundary: the app distinguishes reproducible calculations, conditional assumptions and decisions that still require a person.”

    **Final checks:** opening AI/ownership/advice statements; actual development evidence; correction/source; substantive AI disposition; personal reflection; actual duration under 6:00. Replace pending passages with true completed evidence or disclose the gap explicitly.
    ''',True)
    write('videos/VIDEO_2_TECHNICAL.md',f'''
    # Video 2 — Technical walkthrough

    **Recording draft; maximum 10:00.** Face on camera. Speak both opening statements. Show this root README and a terminal in the capstone folder.

    “A clean user starts the application with `python app.py` and opens the local URL. The numerical application uses the Python standard library; it needs no external package or API key. The optional Purdue inference requires the user's local API key. Missing AI access leaves its gate closed while preserving the numerical review.”

    **Run startup; show the live app.**

    “The frozen case is historical. The review date is October 22; the price and valuation are October 19; the ETF sample ends September 30 and was acquired October 22. December 9 is the capstone preparation date, not a relabeled market-data date.”

    **Show:** `engine.py::evaluate`, preserved `components/intel/model.py`, `data/prices.csv`.

    “The original FCFF engine reconciles financial statements, models spending and working capital, discounts cash flows and translates enterprise value into diluted equity value. I reuse its source rather than copying rounded numbers into a new model. Values are USD per share; corporate statements and shares are in billions, so those units cancel once.

    “The integration takes the low-case value, divides it by the comparison price and computes a nonnegative endpoint-loss fraction. The proposed loss budget divided by that fraction determines a conditional ceiling. The system also applies the satellite and issuer caps. That ceiling is distinct from the admitted position. Admission additionally requires dated shared data, price attractiveness, approved universe/policy, execution evidence, reserve and an independently reviewed AI dossier.

    “The baseline low/base/high values are ${r['values_per_share']['low']:.2f}, ${r['values_per_share']['base']:.2f} and ${r['values_per_share']['high']:.2f}. The conditional ceiling is {r['maximum_conditional_weight']:.4%}; admitted capital is zero.”

    **Demonstrate:** add 0.05 to annual capex/revenue and recalculate. Show `validation/cross_component_results.json`; reset.

    “This disclosed AI-assisted test raises capex by five percentage points each forecast year. Valuation falls, endpoint downside rises and the conditional ceiling tightens. The actual position stays zero because other gates still fail. This checks the end-to-end connection; it does not prove the operating forecast.

    “Now set comparison price to eighteen dollars. The valuation threshold passes, while universe approval and execution do not. This is the cross-component contradiction: an attractive valuation is insufficient for portfolio admission. Set the shared input to Missing and the process gate also closes. Saved numerical diagnostics remain visible; they are not evidence that a missing live input exists.”

    **Show:** AI prompt, actual run if completed, `validate_review` and human review.

    “AI interprets narrative evidence. It cannot write arbitrary commands, invent source IDs or return an investment APPROVE verdict. Exact quotations must occur in the supplied text. Synthetic guard tests verify those controls. Exact quotations can still support a bad inference, so the human disposition remains necessary. Changing the prompt or run invalidates its hash-linked review.”

    **Run/show:** `python tools/check_capstone.py`; `validation/cold_run.json`.

    “Tests reproduce prior outputs and check propagation, interface failures, budget arithmetic and actual HTTP operation. The fresh-copy cold run creates an empty environment and runs the README commands. It is labeled automated; a stranger's independent run is recorded separately.”

    **Insert after genuine completion:** show pre-run GitHub prediction commit, immutable first result and human reconciliation. Explain old/new values and units, prediction versus observation and any divergence. Do not substitute the disclosed capex or eighteen-dollar demonstrations.

    “The remaining limitation is financial validity. These checks establish what the software does. They do not establish future returns, an enforceable maximum loss or committee approval.”
    ''',True)
    write('videos/VIDEO_3_COMMITTEE.md',f'''
    # Video 3 — Committee presentation

    **Recording draft; maximum 8:00. First frame: app ALREADY RUNNING LIVE, face on camera.** Speak the two opening statements above while the live app is visible. Do not open on slides or a static report.

    “Committee members, this is the integrated Intel–Meridian desk. I recommend deferring the Intel addition, with zero live capital. Separately, I recommend revising this system and deferring its use for decisions until the evidence and implementation conditions are satisfied.”

    **Point to:** current capital, base value and connection diagram.

    “The corporate model asks whether Intel's recovery and cash conversion justify its price. The investment component asks what position could fit the portfolio's proposed risk budget and whether it may be admitted. The shared value-and-price interface connects those questions.

    “This is a frozen October research review, prepared in December. The saved price is ninety-two dollars and three cents. Conditional low, base and high values are approximately seven dollars and sixteen cents, twenty-four dollars and ninety-nine cents, and forty dollars and ninety-seven cents. The proposed twenty-percent margin of safety puts the entry-review threshold near nineteen dollars and ninety-nine cents. The price therefore fails the valuation gate.

    “At that saved price, modeled low-case endpoint downside is about ninety-two point two-two percent. A proposed half-percent portfolio endpoint-loss budget gives a conditional Intel ceiling of about zero point five-four percent. That is not the admitted weight. The admitted weight is zero because the required conditions remain unsatisfied.”

    **Live demonstration:** enter $18, recalculate, show the passing price gate and remaining withheld gates; reset.

    “Even this lower hypothetical price does not authorize an allocation. The later portfolio implementation contains four ETFs. Expansion to an individual stock and the new risk policy require committee review. The original mandate does allow some corporate securities, so I am not claiming a categorical stock ban. We also need substantiated execution evidence and a reviewed AI dossier.

    “The existing ETF candidate itself does not establish the return objective. Its historical arithmetic estimate is six point five-eight percent gross and six point three-three percent after assumed additional costs, below the six point five-zero percent planning proxy. No actual rolling five-year CPI-plus-four outcome has been demonstrated.

    “I withhold the combined annual return and volatility forecast because the needed Intel return history and covariance are absent. I also do not present endpoint downside as one-year VaR or a guaranteed loss ceiling. The strongest claim supported today is a transparent conditional admission process.”

    **Show:** failure-budget table and actual validation record.

    “Three risks matter most: source and interface integrity; financial assumptions and measurement; and judgment and delivery integrity. The capex propagation test shows that a corporate spending change tightens the investment ceiling. Missing input availability stops admission. The genuine human changed-input record, when completed, separately tests whether I can predict and reconcile a fresh change without AI.”

    **Replace with actual result before recording:** state one number from the genuine precommitted test and its decision effect. If incomplete, disclose incomplete evidence instead of claiming a result.

    “The action would change only after a refreshed dated packet, a sufficiently attractive price, supported positive cash conversion and two consecutive quarters of execution evidence, approved policy and reconciled portfolio implementation rules. A low price alone is insufficient. Missing sources, stale prices, unexplained claims or spending above the supported path trigger a stop or rebuild.

    “My ask is to revise the system and defer decision use. No capital is requested now. A later committee review must decide whether the conditions have actually been met.”

    **Skeptical question rehearsal:** “Why not buy a very small position now?”

    “Small size reduces exposure but does not repair missing approval, unsupported execution or weak inference. The position ceiling answers a conditional arithmetic question. It does not answer whether the evidence justifies taking the position.”
    ''',True)
    launch=(ROOT/'docs/launch-post.md').read_text(encoding='utf-8')
    print('Launch draft words:',len(launch.split()))

if __name__ == '__main__':
    main()
