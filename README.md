# AI Eval Skills

Use **`$ai-eval`** to answer a practical question about an AI system. Give it the choice you face, a few examples and any existing results. It can build a benchmark from scratch or check one part of an existing evaluation.

One [skill](ai-eval/SKILL.md) routes requests to eight short guides. The [41-check index](ai-eval/references/checklist.md) is available for audits.

## Try it

> $ai-eval We want to replace our ticket classifier with a smaller model. Billing mistakes are expensive. Draft the benchmark before we spend money on a run.

Expect a baseline, labeled examples, a separate billing check and a decision rule. For example, if a candidate improves from 90 to 94 correct answers out of 100 but introduces two billing errors, a zero-new-billing-errors rule blocks the switch. These numbers illustrate the rule.

| Ask | Get |
| --- | --- |
| Did our prompt change help? | Wins and regressions on the same cases |
| Why does the judge favor long answers? | A controlled bias test |
| Did the agent ask before sending? | Trace evidence and a regression case |
| Check GRD-5 only | A judge calibration review |

## Install

Download the repository ZIP or clone it. Copy only the `ai-eval` directory into your agent’s skills folder. Keep its references and templates together. In Codex, use `~/.codex/skills/ai-eval` or `%USERPROFILE%\.codex\skills\ai-eval` on Windows. Start a fresh session and invoke `$ai-eval`.

## Check the starter suite

From the repository root, run this offline with Python 3.8 or later.

```sh
python3 ai-eval/templates/run_eval.py --cases ai-eval/templates/cases-starter.jsonl --dry-run
```

Expect eight development cases. Three holdout examples stay separate. These public examples exercise the runner. Build your own private test set before making a release decision.

See the [runner guide](ai-eval/references/harness-and-operations.md) for live runs, cost estimates and CI. The Python runner scores text responses from compatible Chat Completions endpoints. Agent traces, skill activation and human grading require separate evidence.

The [routing examples](ai-eval/templates/skill-triggers-starter.csv) give expected outcomes for manual testing in your agent. The automated tests check their structure and links.

Run `python3 -m unittest discover -s tests -v` to check the pack locally. No provider account is required.

## Credits and licensing

Inspired by [akhilesh’s reading list](https://x.com/akhileshutup/status/2131704578353627355) and guides from OpenAI, Dominik Kundel and Gabriel Chua. See [sources](ai-eval/references/sources.md) for the mapping. This independent project follows [design-vocab](https://github.com/vandigient/design-vocab-skills) and [game-vocab](https://github.com/vandigient/game-vocab-skills).

No open source license is included. Public visibility alone does not grant redistribution rights.
