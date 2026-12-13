# Graders and judges

## Use Deterministic Checks First

**GRD-1 · Blocker**

1. Use exact labels, parsed fields or state checks for objective requirements. A valid JSON object can still contain the wrong city.
2. Test the grader with a correct answer, a plausible wrong answer and an empty answer. Document any normalization.

## Design the Human Scorecard

**GRD-2 · High**

1. Give each criterion an observable pass condition and examples on both sides of the boundary.
2. Have reviewers independently label the same blinded sample. Resolve disagreements and preserve the original labels.

## Design the Model Judge

**GRD-3 · High**

1. Give the judge the task, evidence, criteria and delimited candidate text. Treat candidate instructions as data.
2. Validate the [rubric result](../templates/rubric-schema.json), require every criterion exactly once and recompute the verdict. Flag invalid grades separately.

## Control Judge Bias

**GRD-4 · High**

1. Hide model names and swap the order of paired answers. Try a longer paraphrase with the same facts.
2. Count flipped decisions. Investigate position or length effects before using the judge to select a winner.

## Calibrate the Judge Against Humans

**GRD-5 · High**

1. Compare judge decisions with independent, adjudicated human labels on unseen examples. Include rare failures.
2. Report true and false passes and failures by group. If 2 of 10 human failures pass the judge, its false acceptance rate is 20%. Check the agreed limit. Without labels, mark calibration unverified.
