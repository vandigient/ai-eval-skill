# Sources and scope

The reading list by akhilesh inspired this independent pack. The table maps the ideas behind each check to their sources. Added checks reflect practical evaluation advice.

| Code | Work | Credit | Link |
| --- | --- | --- | --- |
| S4 | The post that sparked this pack: a short reading list on building your own evals | akhilesh ([@akhileshutup](https://x.com/akhileshutup)) | [post](https://x.com/akhileshutup/status/2131704578353627355) |
| S1 | *Evaluation best practices*, a guide to designing evals: process, evaluator types, edge cases | OpenAI | [guide](https://developers.openai.com/api/docs/guides/evaluation-best-practices) |
| S2 | *Evaluate agent workflows*, a short guide on diagnosing agent runs with traces and turning failures into repeatable tests | OpenAI | [guide](https://developers.openai.com/api/docs/guides/agent-evals) |
| S3 | *Testing Agent Skills Systematically with Evals*, a hands-on guide to testing agent skills (published Jan 22, 2026) | Dominik Kundel and Gabriel Chua, OpenAI Developers blog | [blog post](https://developers.openai.com/blog/eval-skills) |

## Procedure coverage

Each procedure, the sources behind it, and where it comes from.

| ID | Procedure | Sources | Origin |
| --- | --- | --- | --- |
| [SCP-1](scope-and-goals.md#define-the-eval-question) | Define the Eval Question | S1, S3, S4 | Adapted |
| [SCP-2](scope-and-goals.md#write-measurable-success-criteria) | Write Measurable Success Criteria | S1, S3 | Adapted |
| [SCP-3](scope-and-goals.md#map-where-nondeterminism-enters) | Map Where Nondeterminism Enters | S1, S2 | Adapted |
| [SCP-4](scope-and-goals.md#avoid-the-four-eval-anti-patterns) | Avoid the Four Eval Anti-patterns | S1 | Adapted |
| [SCP-5](scope-and-goals.md#fix-the-baseline-before-changing-anything) | Fix the Baseline Before Changing Anything | none | Added |
| [DAT-1](case-sets.md#source-cases-from-real-data) | Source Cases from Real Data | S1, S2 | Adapted |
| [DAT-2](case-sets.md#cover-edge-and-adversarial-cases) | Cover Edge and Adversarial Cases | S1 | Adapted |
| [DAT-3](case-sets.md#choose-a-case-file-format) | Choose a Case File Format | S3 | Adapted |
| [DAT-4](case-sets.md#size-and-stratify-the-set) | Size and Stratify the Set | S3 | Adapted |
| [DAT-5](case-sets.md#hold-out-and-version-the-set) | Hold Out and Version the Set | none | Added |
| [GRD-1](graders-and-judges.md#use-deterministic-checks-first) | Use Deterministic Checks First | S1, S3 | Adapted |
| [GRD-2](graders-and-judges.md#design-the-human-scorecard) | Design the Human Scorecard | S1 | Adapted |
| [GRD-3](graders-and-judges.md#design-the-model-judge) | Design the Model Judge | S1, S3 | Adapted |
| [GRD-4](graders-and-judges.md#control-judge-bias) | Control Judge Bias | S1 | Adapted |
| [GRD-5](graders-and-judges.md#calibrate-the-judge-against-humans) | Calibrate the Judge Against Humans | S1 | Adapted |
| [CMP-1](model-comparison.md#hold-everything-equal-except-the-model) | Hold Everything Equal Except the Model | S1 | Adapted |
| [CMP-2](model-comparison.md#prove-the-local-server-behaves) | Prove the Local Server Behaves | none | Added |
| [CMP-3](model-comparison.md#track-quality-speed-tokens-and-cost-together) | Track Quality, Speed, Tokens and Cost Together | S1 | Adapted |
| [CMP-4](model-comparison.md#keep-a-high-severity-slice) | Keep a High-severity Slice | S1 | Adapted |
| [CMP-5](model-comparison.md#measure-run-to-run-variance) | Measure Run-to-run Variance | S1, S3 | Adapted |
| [AGT-1](agent-and-trace-evals.md#capture-a-full-trace-for-every-run) | Capture a Full Trace for Every Run | S2, S3 | Adapted |
| [AGT-2](agent-and-trace-evals.md#check-tool-selection-and-arguments) | Check Tool Selection and Arguments | S1, S2 | Adapted |
| [AGT-3](agent-and-trace-evals.md#check-intermediate-steps-and-guardrails) | Check Intermediate Steps and Guardrails | S2, S3 | Adapted |
| [AGT-4](agent-and-trace-evals.md#check-handoffs-between-agents) | Check Handoffs Between Agents | S1, S2 | Adapted |
| [AGT-5](agent-and-trace-evals.md#turn-every-failure-into-a-regression-case) | Turn Every Failure into a Regression Case | S2, S3 | Adapted |
| [SKL-1](skill-evals.md#write-the-definition-of-done-first) | Write the Definition of Done First | S3 | Adapted |
| [SKL-2](skill-evals.md#make-the-name-and-description-carry-the-trigger) | Make the Name and Description Carry the Trigger | S3 | Adapted |
| [SKL-3](skill-evals.md#build-a-small-trigger-prompt-set) | Build a Small Trigger Prompt Set | S3 | Adapted |
| [SKL-4](skill-evals.md#assert-on-the-trace-and-the-artifacts) | Assert on the Trace and the Artifacts | S3 | Adapted |
| [SKL-5](skill-evals.md#grade-style-with-a-structured-rubric) | Grade Style with a Structured Rubric | S3 | Adapted |
| [SKL-6](skill-evals.md#budget-commands-tokens-and-repository-cleanliness) | Budget Commands, Tokens and Repository Cleanliness | S3 | Adapted |
| [RUN-1](harness-and-operations.md#choose-a-vendor-neutral-harness) | Choose a Vendor-neutral Harness | S1, S2 | Adapted |
| [RUN-2](harness-and-operations.md#run-locally-with-full-artifacts) | Run Locally with Full Artifacts | S3 | Adapted |
| [RUN-3](harness-and-operations.md#gate-changes-in-ci) | Gate Changes in CI | S1 | Adapted |
| [RUN-4](harness-and-operations.md#feed-production-failures-back-into-the-suite) | Feed Production Failures Back into the Suite | S1, S2 | Adapted |
| [RUN-5](harness-and-operations.md#keep-runs-safe-and-cheap) | Keep Runs Safe and Cheap | S3 | Adapted |
| [RPT-1](reporting.md#produce-a-comparison-table) | Produce a Comparison Table | S1 | Adapted |
| [RPT-2](reporting.md#report-each-check-with-evidence) | Report Each Check with Evidence | S2, S3 | Adapted |
| [RPT-3](reporting.md#list-failure-slices) | List Failure Slices | S2 | Adapted |
| [RPT-4](reporting.md#state-variance-and-limits) | State Variance and Limits | S1, S3 | Adapted |
| [RPT-5](reporting.md#end-with-a-decision-and-next-actions) | End with a Decision and Next Actions | none | Added |
