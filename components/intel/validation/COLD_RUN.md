# Cold-run log

Status: **PASS**. Start 2026-10-20T02:32:12.056479+00:00; finish 2026-10-20T02:32:17.265867+00:00.

New stdlib-only venv --without-pip; no inherited PYTHONPATH or user site; fresh checkout; no copied model outputs/cache; no network

Fresh directory retained: `C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z`.

The original published starter answer-key provenance remains pending. If a sealed human first-run record exists, this cold run verifies its hash/timestamp and replays the result; it never fabricates a first-run prediction or replaces its original execution date.

## Create fresh virtual environment (no pip/dependencies)

Start: 2026-10-20T02:32:12.194417+00:00; exit: 0

Command: `"C:\Users\samst\Downloads\AI Courses\AIFinance2026\.venv\Scripts\python.exe" -B -m venv --without-pip "C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\venv"`

```text
```

## Record fresh interpreter and isolation

Start: 2026-10-20T02:32:12.623937+00:00; exit: 0

Command: `"C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\venv\Scripts\python.exe" -B -c "import sys,site; print(sys.version); print(\"prefix:\",sys.prefix); print(\"base_prefix:\",sys.base_prefix); print(\"user_site_enabled:\",site.ENABLE_USER_SITE); print(\"path:\",sys.path)"`

```text
3.14.7 (main, Sep  1 2026, 14:17:30) [MSC v.1944 64 bit (AMD64)]
prefix: C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\venv
base_prefix: C:\Users\samst\AppData\Roaming\uv\python\cpython-3.14-windows-x86_64-none
user_site_enabled: False
path: ['', 'C:\\Users\\samst\\AppData\\Roaming\\uv\\python\\cpython-3.14-windows-x86_64-none\\python314.zip', 'C:\\Users\\samst\\AppData\\Roaming\\uv\\python\\cpython-3.14-windows-x86_64-none\\DLLs', 'C:\\Users\\samst\\AppData\\Roaming\\uv\\python\\cpython-3.14-windows-x86_64-none\\Lib', 'C:\\Users\\samst\\AppData\\Roaming\\uv\\python\\cpython-3.14-windows-x86_64-none', 'C:\\Users\\samst\\Downloads\\AI Courses\\AIFinance2026\\tmp\\intel_cold_20261020T023212056479Z\\venv', 'C:\\Users\\samst\\Downloads\\AI Courses\\AIFinance2026\\tmp\\intel_cold_20261020T023212056479Z\\venv\\Lib\\site-packages']
```

## document_inputs.py 

Start: 2026-10-20T02:32:12.924008+00:00; exit: 0

Command: `"C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\venv\Scripts\python.exe" -B "C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\checkout\Project1_Intel\document_inputs.py"`

```text
Generated SOURCES.md, ASSUMPTIONS.md and HISTORY.md; every scalar assumption has a challenge entry.
```

## model.py --export

Start: 2026-10-20T02:32:13.337533+00:00; exit: 0

Command: `"C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\venv\Scripts\python.exe" -B "C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\checkout\Project1_Intel\model.py" --export`

```text
Intel | 2026-10-19 | base | USD/share
FCFF DCF: $24.99; comparison $92.03; WACC 10.025%; g 3.0%
EV 152.973bn; equity 137.388bn; diluted shares 5.498105262bn; TV/EV 78.0%
Year      Revenue        EBIT        FCFF        Cash        Debt      New debt
2027       68.845       9.604       3.688      46.283      47.537       0.000
2028       75.355      13.913       7.016      49.161      45.537       0.000
2029       81.298      18.104      10.426      55.537      43.537       0.000
2030       86.994      21.295      13.113      64.691      41.537       0.000
2031       91.893      23.756      15.391      76.213      39.537       0.000
Historical and projected statement checks: PASS
Saved RESULTS.md, report.html and outputs/ (all cases, sensitivity, reverse DCF and stresses).
```

## verify.py 

Start: 2026-10-20T02:32:13.746422+00:00; exit: 0

Command: `"C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\venv\Scripts\python.exe" -B "C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\checkout\Project1_Intel\verify.py"`

```text
PASS: 87 source comparisons, historical and all projected ties, 9 adversarial/economic tests.
```

## validation_suite.py 

Start: 2026-10-20T02:32:16.561673+00:00; exit: 0

Command: `"C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\venv\Scripts\python.exe" -B "C:\Users\samst\Downloads\AI Courses\AIFinance2026\tmp\intel_cold_20261020T023212056479Z\checkout\Project1_Intel\validation_suite.py"`

```text
PASS: captured ABG reconciliation, exact synthetic FCFF case, independent XBRL definition check, precommitted AI directional test, 75 DCF grid points, boundary/bridge failure tests, peer definitions. Human record: COMPLETE; precommit integrity and independent replay PASS. Original published key provenance remains pending.
```

## Reconciliation

```json
{
  "canonical_results_sha256": "d8e5fb3922c4811d1b6c64e5a2644e776b6fe66a47674134cd2d89fef06669ab",
  "cold_results_sha256": "d8e5fb3922c4811d1b6c64e5a2644e776b6fe66a47674134cd2d89fef06669ab",
  "json_exactly_equal": true,
  "source_inputs_sha256": "b331d197bf3b6d5adb54e1a837c04ac628eabc9e2ca450231099863c85188953",
  "source_engine_sha256": "9f28cef0f17f32e4091122481db6c30f22cddcf6850cac121f314f3996c4d637"
}
```
