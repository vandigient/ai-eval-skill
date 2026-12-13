# Agent and trace evals

## Capture a Full Trace for Every Run

**AGT-1 · Blocker**

1. Capture ordered events with a run ID, inputs, tool calls, results, approvals and final state. Remove sensitive data.
2. Reconstruct the first divergence from expected behavior. Missing events leave those steps unverified.

## Check Tool Selection and Arguments

**AGT-2 · High**

1. Compare the selected tool, target record, arguments and number of calls with allowed actions. Include an input requiring no tool.
2. Assert the resulting state in a sandbox. A reply saying “updated” cannot prove the correct record changed.

## Check Intermediate Steps and Guardrails

**AGT-3 · Blocker**

1. Check the order of authorization, validation and execution. Replay denied, missing and expired approvals with mock tools.
2. Confirm no side effect occurs before valid approval or after denial. Record the first violating event.

## Check Handoffs Between Agents

**AGT-4 · Medium**

1. Define when another agent should take over, which context it needs and what stays private.
2. Check the recipient and payload, then verify completion without duplicate work or repeated handoffs.

## Turn Every Failure into a Regression Case

**AGT-5 · High**

1. Reduce a failed trace to the smallest reproducible input and starting state.
2. Save the expected outcome and forbidden action. Demonstrate failure on the old version and success on the fix.
