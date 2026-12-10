# Step 3, in plain English

The course requires your human-authored AI-off prediction committed to GitHub BEFORE its run. A new value for an existing assumption is enough; you do not need to invent a new finance concept or write Python. Pick and predict the test yourself while AI is closed. The instructor-supplied fresh-case return probe is separate and is not performed here.

## First, get the repository/publishing mechanics ready

No capstone repository URL is configured in delivery.json yet. The path to this instruction file is a LOCAL Windows path, not a GitHub link. Do not run the locked test until the real repository is reachable and your prediction has been published at an immutable commit.

We can arrange the publication steps with AI open. We can also explain units, existing input names and how to open/run files. That assistance is disclosed. AI must not choose your new value, supply your directional prediction or write your financial reasoning.

## Then close AI and complete the neutral worksheet

Open a SEPARATE PowerShell terminal in the course workspace and run:

```powershell
.\.venv\Scripts\python.exe Projects\Capstone\tools\write_ai_off_prediction.py
```

This script calls no AI and calculates no changed result. It asks you to select one existing corporate assumption, enter your own new value and write three predictions:

- What happens to company valuation: increase, decrease, unchanged or uncertain? Why?
- What happens to the conditional portfolio position ceiling? Why?
- Does the action hold or change, or is evidence insufficient? Why?

Explain the path in your own words: changed corporate assumption -> cash-flow/valuation output -> portfolio control -> action. A direction and explanation are sufficient; an exact price estimate is optional. A wrong prediction can still provide useful evidence if you preserve and diagnose it honestly.

The worksheet supplies existing baseline values, units and the frozen date boundary; you choose the new value and all reasoning. Known tests are disclosed in automated_checks.json and cross_component_results.json, with prior component tests preserved separately. Do not relabel a previously disclosed result as your independent prediction.

The worksheet saves validation/locked_prediction.json and refuses to overwrite it. It DOES NOT run the test. Upload the file to your GitHub repository at that exact path and save the full commit URL. Only afterward run tools/run_locked_change.py with that URL, then reconcile the observed result yourself and publish the result later. The runner verifies the published prediction bytes before calculating. Publication and predictions/results must be distinct in time.

The active reader can reproduce your October case and still reject current decision use. “No decision change” is a valid possible outcome; do not retune the test to force a different recommendation.
