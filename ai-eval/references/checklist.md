# Audit checklist

Use the baseline severity below unless the project calls for a different one. Explain changes. Record each finding in the [report](../templates/report-template.md). See [sources](sources.md) for credits.

| ID | Procedure | Base severity | Origin | Module |
| --- | --- | --- | --- | --- |
| SCP-1 | [Define the Eval Question](scope-and-goals.md#define-the-eval-question) | Blocker | Adapted | Scope and goals |
| SCP-2 | [Write Measurable Success Criteria](scope-and-goals.md#write-measurable-success-criteria) | High | Adapted | Scope and goals |
| SCP-3 | [Map Where Nondeterminism Enters](scope-and-goals.md#map-where-nondeterminism-enters) | Medium | Adapted | Scope and goals |
| SCP-4 | [Avoid the Four Eval Anti-patterns](scope-and-goals.md#avoid-the-four-eval-anti-patterns) | High | Adapted | Scope and goals |
| SCP-5 | [Fix the Baseline Before Changing Anything](scope-and-goals.md#fix-the-baseline-before-changing-anything) | High | Added | Scope and goals |
| DAT-1 | [Source Cases from Real Data](case-sets.md#source-cases-from-real-data) | Blocker | Adapted | Case sets |
| DAT-2 | [Cover Edge and Adversarial Cases](case-sets.md#cover-edge-and-adversarial-cases) | High | Adapted | Case sets |
| DAT-3 | [Choose a Case File Format](case-sets.md#choose-a-case-file-format) | Medium | Adapted | Case sets |
| DAT-4 | [Size and Stratify the Set](case-sets.md#size-and-stratify-the-set) | Medium | Adapted | Case sets |
| DAT-5 | [Hold Out and Version the Set](case-sets.md#hold-out-and-version-the-set) | Medium | Added | Case sets |
| GRD-1 | [Use Deterministic Checks First](graders-and-judges.md#use-deterministic-checks-first) | Blocker | Adapted | Graders and judges |
| GRD-2 | [Design the Human Scorecard](graders-and-judges.md#design-the-human-scorecard) | High | Adapted | Graders and judges |
| GRD-3 | [Design the Model Judge](graders-and-judges.md#design-the-model-judge) | High | Adapted | Graders and judges |
| GRD-4 | [Control Judge Bias](graders-and-judges.md#control-judge-bias) | High | Adapted | Graders and judges |
| GRD-5 | [Calibrate the Judge Against Humans](graders-and-judges.md#calibrate-the-judge-against-humans) | High | Adapted | Graders and judges |
| CMP-1 | [Hold Everything Equal Except the Model](model-comparison.md#hold-everything-equal-except-the-model) | Blocker | Adapted | Model comparison |
| CMP-2 | [Prove the Local Server Behaves](model-comparison.md#prove-the-local-server-behaves) | High | Added | Model comparison |
| CMP-3 | [Track Quality, Speed, Tokens and Cost Together](model-comparison.md#track-quality-speed-tokens-and-cost-together) | High | Adapted | Model comparison |
| CMP-4 | [Keep a High-severity Slice](model-comparison.md#keep-a-high-severity-slice) | Blocker | Adapted | Model comparison |
| CMP-5 | [Measure Run-to-run Variance](model-comparison.md#measure-run-to-run-variance) | High | Adapted | Model comparison |
| AGT-1 | [Capture a Full Trace for Every Run](agent-and-trace-evals.md#capture-a-full-trace-for-every-run) | Blocker | Adapted | Agent and trace evals |
| AGT-2 | [Check Tool Selection and Arguments](agent-and-trace-evals.md#check-tool-selection-and-arguments) | High | Adapted | Agent and trace evals |
| AGT-3 | [Check Intermediate Steps and Guardrails](agent-and-trace-evals.md#check-intermediate-steps-and-guardrails) | Blocker | Adapted | Agent and trace evals |
| AGT-4 | [Check Handoffs Between Agents](agent-and-trace-evals.md#check-handoffs-between-agents) | Medium | Adapted | Agent and trace evals |
| AGT-5 | [Turn Every Failure into a Regression Case](agent-and-trace-evals.md#turn-every-failure-into-a-regression-case) | High | Adapted | Agent and trace evals |
| SKL-1 | [Write the Definition of Done First](skill-evals.md#write-the-definition-of-done-first) | Blocker | Adapted | Skill evals |
| SKL-2 | [Make the Name and Description Carry the Trigger](skill-evals.md#make-the-name-and-description-carry-the-trigger) | High | Adapted | Skill evals |
| SKL-3 | [Build a Small Trigger Prompt Set](skill-evals.md#build-a-small-trigger-prompt-set) | High | Adapted | Skill evals |
| SKL-4 | [Assert on the Trace and the Artifacts](skill-evals.md#assert-on-the-trace-and-the-artifacts) | Blocker | Adapted | Skill evals |
| SKL-5 | [Grade Style with a Structured Rubric](skill-evals.md#grade-style-with-a-structured-rubric) | Medium | Adapted | Skill evals |
| SKL-6 | [Budget Commands, Tokens and Repository Cleanliness](skill-evals.md#budget-commands-tokens-and-repository-cleanliness) | Medium | Adapted | Skill evals |
| RUN-1 | [Choose a Vendor-neutral Harness](harness-and-operations.md#choose-a-vendor-neutral-harness) | High | Adapted | Harness and operations |
| RUN-2 | [Run Locally with Full Artifacts](harness-and-operations.md#run-locally-with-full-artifacts) | High | Adapted | Harness and operations |
| RUN-3 | [Gate Changes in CI](harness-and-operations.md#gate-changes-in-ci) | Medium | Adapted | Harness and operations |
| RUN-4 | [Feed Production Failures Back into the Suite](harness-and-operations.md#feed-production-failures-back-into-the-suite) | Medium | Adapted | Harness and operations |
| RUN-5 | [Keep Runs Safe and Cheap](harness-and-operations.md#keep-runs-safe-and-cheap) | High | Adapted | Harness and operations |
| RPT-1 | [Produce a Comparison Table](reporting.md#produce-a-comparison-table) | High | Adapted | Reporting |
| RPT-2 | [Report Each Check with Evidence](reporting.md#report-each-check-with-evidence) | High | Adapted | Reporting |
| RPT-3 | [List Failure Slices](reporting.md#list-failure-slices) | Medium | Adapted | Reporting |
| RPT-4 | [State Variance and Limits](reporting.md#state-variance-and-limits) | Medium | Adapted | Reporting |
| RPT-5 | [End with a Decision and Next Actions](reporting.md#end-with-a-decision-and-next-actions) | Medium | Added | Reporting |
