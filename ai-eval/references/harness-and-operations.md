# Harness and operations

## Choose a Vendor-neutral Harness

**RUN-1 · High**

1. Match the harness to the evidence. Use the Python runner for single-turn text, [Promptfoo](../templates/promptfoo.yaml) for a configurable example, or an instrumented agent for actions.
2. Verify the chosen harness captures the required outputs and failure states before scaling up.

## Run Locally with Full Artifacts

**RUN-2 · High**

1. Validate the file offline, then run a small sample against an authorized endpoint. Use a fresh output directory.
2. Check that every selected case has one trace per repeat and that counts reconcile with the summary.

## Gate Changes in CI

**RUN-3 · Medium**

1. Set thresholds before the run. Test the pipeline with a known regression, an unavailable endpoint and a clean fixture.
2. Confirm failures stop the build, missing evidence blocks promotion and restricted artifacts stay private.

## Feed Production Failures Back into the Suite

**RUN-4 · Medium**

1. Review permitted incident reports regularly. Remove personal data, group duplicates and confirm the expected behavior with a reviewer.
2. Add each distinct failure to development tests, record its origin and preserve an independent holdout.

## Keep Runs Safe and Cheap

**RUN-5 · High**

1. Multiply selected cases by repeats and candidates. Estimate input and maximum output charges, including separate judge calls.
2. Set request and spend limits. Use test accounts, disposable state and simulated side effects. Stop if the endpoint or data scope changes.

## Run a text benchmark

Run from the repository root with Python 3.8+. If installed separately, point the paths at the skill directory. Use trusted checks and sanitized prompts. The runner saves full inputs and outputs locally.

```sh
runner=ai-eval/templates/run_eval.py
cases=ai-eval/templates/cases-starter.jsonl
python3 "$runner" --cases "$cases" --repeat 3 --dry-run
```

This validates both splits and plans 24 development requests. For a live run, set `EVAL_BASE_URL` to the API root including any version path and `EVAL_MODEL` to an available model. Supply `EVAL_API_KEY` through your secret manager only if needed. Clear unrelated credentials before switching endpoints. The server must accept POST requests at `/chat/completions` under the API root, with temperature and max_tokens.

```sh
python3 "$runner" --cases "$cases" --repeat 3 --out results/baseline
# Change EVAL_MODEL only, then run the candidate.
python3 "$runner" --cases "$cases" --repeat 3 --out results/candidate
```

Read `report.md` first. Match `config.json` settings and case hashes for model comparisons. Inspect `summary.json` by category and join `traces.jsonl` by case ID and repeat. Pass rate counts successful attempts over all attempts, including errors. All-pass and any-pass count cases. Latency uses successful responses, including wrong answers. Both token prices per million (`--price-in`, `--price-out`) and complete usage are required for a cost estimate.

For a separate final check, use a fresh directory and `--split holdout --fail-on-high`. Add `--fail-under 0.90` only if 90% is the agreed minimum for that split. A missing high-severity group invalidates that gate. Exit 0 means the run completed within configured gates, 1 indicates invalid input or a missed gate, and 2 indicates request errors or CLI parsing errors. Without gates, wrong answers alone do not change the exit code.
