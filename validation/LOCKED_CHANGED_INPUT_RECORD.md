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
