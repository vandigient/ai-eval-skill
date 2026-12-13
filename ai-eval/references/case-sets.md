# Case sets

## Source Cases from Real Data

**DAT-1 · Blocker**

1. Sample permitted logs across dates, tasks and users. Include reported failures. Remove identifiers and secrets before saving examples.
2. Tag each case by origin. If only synthetic cases exist, identify what real traffic must confirm.

## Cover Edge and Adversarial Cases

**DAT-2 · High**

1. Pair ordinary inputs with typos, missing context, conflicting requests and misleading text in documents.
2. Label the expected answer or safe action for each variant. Include cases where asking for clarification is correct.

## Choose a Case File Format

**DAT-3 · Medium**

1. Give every row a stable ID, prompt and at least one check. Add category, origin, severity and split. Keep expected answers outside the prompt.
2. Validate [starter JSONL](../templates/cases-starter.jsonl) with the runner. For skill selection use the [trigger CSV](../templates/skill-triggers-starter.csv).

## Size and Stratify the Set

**DAT-4 · Medium**

1. Count cases by task, language and risk. Compare the mix with traffic and add rare costly failures deliberately.
2. Report counts per group. Show stress tests separately or weight by documented traffic shares when estimating production performance.

## Hold Out and Version the Set

**DAT-5 · Medium**

1. Group related conversations, duplicates and paraphrases before splitting. Keep each group on one side.
2. Version the split. Tune on dev and reserve a private holdout for the decision. Replace exposed cases before the next independent test.

## Write a case

Use one JSON object per line. This example grades the entire trimmed label, ignoring case.

```json
{"id":"refund-1","split":"dev","category":"billing","origin":"synthetic","severity":"high","system":"Return billing or other.","prompt":"Where is my refund?","checks":[{"type":"equals","value":"billing","ci":true}]}
```

IDs must be unique. The runner defaults to `dev` and `normal`. Use `holdout` for reserved cases and `high` for critical ones. Every check must pass.

| Check | Argument |
| --- | --- |
| equals, contains, not_contains | String `value`. Optional `ci` ignores case. |
| regex, not_regex | Python `pattern` searched in trimmed text. Optional `ci` ignores case. |
| json_valid | None. Parse the raw response as JSON. |
| json_keys | Array `keys` of required top-level names |
| json_equals | Full JSON `value`, ignoring object key order |
| max_words | Positive integer `value` using whitespace splitting |

A keyword or length test covers only that property. Add human review for meaning, completeness or subtle disclosure.
