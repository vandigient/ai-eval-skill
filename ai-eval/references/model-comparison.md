# Model comparison

## Hold Everything Equal Except the Model

**CMP-1 · Blocker**

1. Match case IDs, grading, sampling, tools and budgets. Change only the model, or only the prompt for a prompt test. Alternate execution order to reduce timing bias.
2. Count wins, losses and ties on matched cases. Label simultaneous changes as a system comparison.

## Prove the Local Server Behaves

**CMP-2 · High**

1. Send one harmless known-answer case. Check roles, response format, token limits and usage. Record hardware, quantization, context length and concurrency.
2. Confirm supported settings and separate cold starts from steady runs. Record any fallback or ignored option.

## Track Quality, Speed, Tokens and Cost Together

**CMP-3 · High**

1. Measure per-request correctness, wall time, token usage and errors under comparable load. Record the price source and date.
2. Report median and p95 latency with sample size. Estimate cost from both token counts and rates. State local hardware assumptions or leave cost unknown.

## Keep a High-severity Slice

**CMP-4 · Blocker**

1. Identify costly mistakes in advance, such as routing a refund to the wrong queue. Tag these cases as high severity.
2. Show failures and totals for this group separately. Apply its agreed limit even if the overall score improves. An empty group supplies no evidence.

## Measure Run-to-run Variance

**CMP-5 · High**

1. Repeat identical configurations. Compare scores per repeat and cases that pass every time versus at least once.
2. For uncertainty, resample matched case IDs together with all their repeats and compute the paired score difference. If the interval spans meaningful gains and losses, collect more independent cases.
