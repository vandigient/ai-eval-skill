# Scope and goals

## Define the Eval Question

**SCP-1 · Blocker**

1. Name the task, current behavior and change under consideration. Identify the user who bears the cost of an error.
2. Write one decision, such as “Replace the classifier if billing accuracy holds and cost falls.”

## Write Measurable Success Criteria

**SCP-2 · High**

1. Define the metric, denominator, direction and minimum useful change before looking at results. Separate hard limits from preferences.
2. Record the agreed thresholds, how to handle ties and which missing measurements block a decision.

## Map Where Nondeterminism Enters

**SCP-3 · Medium**

1. List what can vary across runs, including sampling, retrieved documents, tool state and reviewer choices.
2. Freeze what you can. Log the rest and repeat a fixed input to measure instability.

## Avoid the Four Eval Anti-patterns

**SCP-4 · High**

1. Look for four traps. Do the cases resemble actual requests? Are scores tied to outcomes? Can a reviewer reproduce them? Has someone checked the grader?
2. Replace an irrelevant benchmark, proxy metric, subjective impression or unchecked grader with an observable test.

## Fix the Baseline Before Changing Anything

**SCP-5 · High**

1. Save the current prompt, model revision, settings, cases, grader version and results together.
2. Rerun that configuration before comparing changes. Flag drift if the original result no longer holds.
