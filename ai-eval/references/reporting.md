# Reporting

## Produce a Comparison Table

**RPT-1 · High**

1. Use the [report template](../templates/report-template.md). Align case versions, settings and units across candidates.
2. Show counts alongside rates, critical failures, errors, latency and cost. Mark unavailable measures explicitly.

## Report Each Check with Evidence

**RPT-2 · High**

1. Link each finding to a sanitized case ID, trace event, file or command result.
2. Use PASS for observed success, FAIL for observed violations, N.A. for inapplicable checks with a reason and UNVERIFIED for missing evidence.

## List Failure Slices

**RPT-3 · Medium**

1. Group misses by task, language, risk or failure type. Separate service errors from incorrect answers.
2. Give a numerator, denominator and example for each important group. Flag small samples and overlapping groups.

## State Variance and Limits

**RPT-4 · Medium**

1. Show repeat scores, independent case count and uncertainty. Identify missing groups, reused holdouts and grading limits.
2. State which conclusions survive these limits and which need another test.

## End with a Decision and Next Actions

**RPT-5 · Medium**

1. Apply the original decision rule. A critical breach blocks release. Missing required evidence makes the decision inconclusive unless a known breach already blocks it.
2. Lead with the decision, the strongest evidence and the smallest next action that could change it.
