# Locked Changed-Input Record — published; assistance disclosed

**Current status:** Pre-run prediction and first result verified; human reconciliation published with disclosed AI presentation assistance. Original prediction, first result and Sam's reconciliation are preserved unchanged. Strict AI-off reconciliation is not established; do not certify the entire exercise as AI-off.

## Immutable chronology (UTC, December 10, 2026)

| Event | Time | Evidence |
| --- | --- | --- |
| Sam's prediction timestamp | 05:38:23.583595 | [Original prediction](locked_prediction.json) |
| Prediction committed before run | 05:46:58 | [Prediction commit](https://github.com/StewHubGit/Capstone-Project/commit/4b91a689315a26fba78b9f110bd174796a9e7931) |
| Runner verified published prediction bytes | 05:58:04.267006 | [First result](locked_first_result.json) |
| First result saved | 05:58:04.282210 | Same immutable first-result file |
| Result and reconciliation first published at repository root | 06:11:15 | [Initial result commit](https://github.com/StewHubGit/Capstone-Project/commit/61a07841f5dddaf36e57b5145f8302bf35fc6efa) |
| Result/reconciliation published under validation/ | 06:14:25 | [Corrected-path commit](https://github.com/StewHubGit/Capstone-Project/commit/dbe09adfc66db49a1d517c86299ad1c3d65273be) |

Anonymous GitHub API/raw-file reads confirmed all three validation files match local bytes exactly. [Verification, hashes and disclosure](github_validation_verification.json).

## Experiment and observation

Author: Sam Stewart. Input: `nwc_ratio`, 0.12 to 0.10, decimal fraction of annual revenue (12% to 10%). All other inputs fixed. Historical review October 22, 2026; INTC price/valuation October 19; ETF endpoint September 30, acquired October 22.

Actual command, invoked through the workspace launcher:

```console
python tools/run_locked_change.py --commit-url https://github.com/StewHubGit/Capstone-Project/commit/4b91a689315a26fba78b9f110bd174796a9e7931
```

The runner verifies the published prediction before calculation and refuses to overwrite the first result. This documentation pass did not rerun it.

| Output | Original | Changed |
| --- | ---: | ---: |
| Low value/share | $7.162906 | $7.417602 |
| Base value/share | $24.988164 | $25.294534 |
| High value/share | $40.966194 | $41.324092 |
| Entry review threshold | $19.990531 | $20.235628 |
| Conditional weight ceiling | 0.542201% | 0.543833% |
| Admitted Intel dollars | $0 | $0 |
| Action | Defer Intel addition | Defer Intel addition |

The base-value difference is $0.306370 per share. The conditional-weight difference is 0.001632 percentage points. [Sam's separate reconciliation](locked_reconciliation.md) contains his expected/actual comparison, unchanged action, date check and reversal conditions. His original prediction and financial reasoning remain in the linked JSON, without edits.

## Assistance and limits

Sam self-attested that AI was closed when predicting. GitHub chronology and matching bytes establish publication before the run; they cannot independently establish offline conduct. After the run, Sam returned to chat for help locating/interpreting file labels. Codex displayed the saved prediction and a table of actual saved outputs, plus neutral prompts and save/upload instructions, before Sam saved his own reconciliation. Therefore the post-run reconciliation has disclosed AI presentation assistance. It must not be represented as wholly AI-off. Review the course requirement with this boundary visible; do not erase this run or retrofit its history.

The disclosed automated capex/price/shared-input tests are separate. No instructor-supplied AI-closed fresh-case return probe, independent human cold review or current valuation is claimed here.
