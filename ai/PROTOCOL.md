# Purdue review and admissible manual fallback

**Citation-interface revision after actual runs:** the current model schema selects `quote_id` from a supplied source-derived `QUOTE_CATALOG`; the guard resolves it to the exact text and checks source membership. Free-text legacy responses retain strict exact-quotation validation. The first two actual responses remain rejected and preserved; see `validation/PURDUE_FIRST_RUN_REVIEW.md` and `validation/PURDUE_SECOND_RUN_REVIEW.md`. Human review must evaluate the meaning, not merely that an ID exists.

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
