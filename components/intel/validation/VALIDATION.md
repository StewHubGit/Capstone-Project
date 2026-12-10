# Extended validation evidence

The human AI-off record is validated only after a sealed first execution exists; its original timestamp/hash is preserved. Original weekly-starter answer-key provenance still awaits the published source; the captured ABG answers are labeled accordingly.

## Known answers

| Year | Metric | Expected | Actual | Result |
| --- | --- | --- | --- | --- |
| 2026 | revenue | 18323.0 | 18322.982 | PASS at published-display precision |
| 2026 | operating_income | 844.2 | 844.16292 | PASS at published-display precision |
| 2026 | net_income | 413.6 | 413.61299 | PASS at published-display precision |
| 2026 | fcfe | 211.4 | 211.44144 | PASS at published-display precision |
| 2026 | cash | 101.8 | 101.84144 | PASS at published-display precision |
| 2030 | revenue | 19678.3 | 19678.28594 | PASS at published-display precision |
| 2030 | operating_income | 971.4 | 971.39738 | PASS at published-display precision |
| 2030 | net_income | 527.5 | 527.48854 | PASS at published-display precision |
| 2030 | fcfe | 342.3 | 342.28138 | PASS at published-display precision |
| 2030 | cash | 719.8 | 719.75869 | PASS at published-display precision |
| value | equity_value | 5237.34 | 5237.34 | PASS |
| value | per_share | 291.75 | 291.75 | PASS |

ABG arithmetic matches the prior Lab 09 captured answers, including $291.75/share. Original published key not yet independently available. A separate exact FCFF level-perpetuity case gives EV 10 / 10% = 100 USD bn and agrees with the production valuation engine.

## Independent source and definition check

{
  "status": "PASS",
  "source": "Q26 / Notes 5 and statements pp. 5-6",
  "raw_html_sha256": "766bbc471bda828759d97693ab939211834b912cfd9edbf207a987e431ee604c",
  "method": "Independent inline-XBRL concepts, consolidated instant contexts, explicit scaling; no shared table parser",
  "facts": [
    {
      "concept": "CashAndCashEquivalentsAtCarryingValue",
      "date": "2026-06-27",
      "unit": "USD billions after XBRL scale conversion",
      "value": 12.874,
      "context": "c-6"
    },
    {
      "concept": "AvailableForSaleSecuritiesDebtSecuritiesCurrent",
      "date": "2026-06-27",
      "unit": "USD billions after XBRL scale conversion",
      "value": 16.853,
      "context": "c-6"
    }
  ],
  "unrestricted_liquidity_bn": 29.727000000000004,
  "definition": "Cash + liquid short-term investments = 29.727; exclude 0.723 restricted cash in other assets; do not substitute 13.597 cash-flow cash for 12.874 balance-sheet unrestricted cash."
}

## AI directional prediction committed before execution

{
  "status": "PASS",
  "author": "AI, not human AI-off",
  "precommit_sha256": "6b039ba00ae9fda6cd1917ebe6cf8929c8ed1ec2a498948c0b27490e940d3882",
  "hash_convention": "SHA256 of UTF-8 text with LF newlines, as printed before execution; original precommit retained",
  "precommit_file_sha256": "8748b85cc076d058b99a02c84140ab1d4b34cce2a0ed38236518859ece4419c9",
  "precommit_timestamp": "2026-10-20T02:10:26.752038+00:00",
  "execution_started_utc": "2026-10-20T02:32:11.639195+00:00",
  "old_input": 0.25,
  "new_input": 0.4,
  "units": "fraction of disclosed strategic equity investment book value; 25% to 40%, +15 percentage points",
  "expected": {
    "enterprise_value": "unchanged",
    "annual_fcff": "unchanged",
    "parent_equity_value": "decrease",
    "per_share_value": "decrease"
  },
  "actual": {
    "enterprise_value": "unchanged",
    "annual_fcff": "unchanged",
    "parent_equity_value": "decrease",
    "per_share_value": "decrease"
  },
  "old_per_share_usd": 24.98816407006398,
  "new_per_share_usd": 24.758721391198076,
  "equity_delta_bn": -1.2615000000000123,
  "decision_effect": "Watch/defer unchanged",
  "failure_diagnosis_or_no_change_reason": "No failure. Operating FCFF and EV do not change because the haircut applies only to a nonoperating asset in the equity bridge."
}

## DCF boundaries, monotonicity and ownership bridge

| Test | Result | Evidence |
| --- | --- | --- |
| low | PASS | WACC up => value down; growth up => value up where terminal ROIC exceeds WACC; every EV bridge reconciles |
| base | PASS | WACC up => value down; growth up => value up where terminal ROIC exceeds WACC; every EV bridge reconciles |
| high | PASS | WACC up => value down; growth up => value up where terminal ROIC exceeds WACC; every EV bridge reconciles |
| WACC = g | PASS: refused | Require 0 <= growth < WACC and growth < positive terminal ROIC |
| WACC below g | PASS: refused | Require 0 <= growth < WACC and growth < positive terminal ROIC |
| negative g | PASS: refused | Require 0 <= growth < WACC and growth < positive terminal ROIC |
| g = ROIC | PASS: refused | Require 0 <= growth < WACC and growth < positive terminal ROIC |
| Nonpositive terminal earnings | PASS: refused | Nonpositive terminal NOPAT: select a recovery path or explicit liquidation method |
| Highest-risk silent failure: omitted NCI deduction | PASS: detected | Independent EV-to-equity ledger: 153.125319484 != 137.387556361; gap 15.737763122 |

Growth monotonicity is conditional on incremental returns. At 6% ROIC below a 10.025% WACC, growth can destroy value; do not force a universally increasing-growth rule.

The highest-risk silent failure is omitting the NCI claim while all statements still balance. The deliberate corrupted valuation is rejected by an independent ownership bridge. Full stress scenarios, including funding needs, remain in outputs/results.json.

## Peer policy and multiple definitions

{
  "status": "PASS with explicit qualifications",
  "policy_date": "2026-09-10",
  "policy_file": "SamStewart\\Intel-research\\Intel_2026-09-10_peer_PE.md",
  "policy_sha256": "c9fb831160585cdf57d9b4bb53405aa5454b5767b4ea7ac20759827a4b8a4039",
  "calculation_date": "2026-10-19",
  "price_basis": "same-date unadjusted USD close",
  "ev_definition": "price x estimated diluted claims + borrowing/finance claims + NCI - unrestricted cash/short-term investments; operating leases remain operating; no strategic-investment deduction in either raw comp EV",
  "equity_multiple": "price / LTM reported continuing diluted EPS; Intel NM due to losses",
  "qualifications": [
    "AMD is fabless vs Intel integrated manufacturing",
    "LTM EPS sums period ratios with different share denominators",
    "Altera/AMD disposal/acquisition perimeters differ",
    "AMD weighted Q2 diluted shares are a current-claim proxy",
    "Intel finance-lease claim is a disclosed-basis reserve, not an October liability fact",
    "Qualified peers are contextual; no mechanical averaging"
  ]
}

## Human locked record

{
  "status": "COMPLETE; precommit integrity and independent replay PASS",
  "precommit_sha256": "f5660b6d0e3faad7df2ad1f843bb89788d714f17e6976270b3fdc65abb6b2c23",
  "precommit_timestamp_utc": "2026-10-20T02:30:52.409460+00:00",
  "first_execution_utc": "2026-10-20T02:30:52.474816+00:00",
  "actual_value_per_share_usd": 24.681793743674174,
  "inside_human_range": true,
  "direction_match": true,
  "decision_effect": "Watch/defer remains; no initiation at the dated price"
}

See [Locked Changed-Input Record](LOCKED_CHANGED_INPUT_RECORD.md) for the human prediction, AI-off confirmation, old/new input and units, precommit timestamp/hash, expected/actual directions, value-range comparison, decision effect and diagnosis. The older September OAT lock remains a retrospective reproducibility check.

## Cold run and AI-output review

See [cold-run log](COLD_RUN.md) when generated, and [AI output review](AI_OUTPUT_REVIEW.md). The full machine-readable checks and 75-point scenario/WACC/g grid are saved in validation_results.json.
