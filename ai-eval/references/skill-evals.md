# Skill evals

## Write the Definition of Done First

**SKL-1 · Blocker**

1. Specify the expected artifact, permitted edits and observable completion condition for a representative request.
2. Write an acceptance check that would catch an incomplete result even if the final message claims success.

## Make the Name and Description Carry the Trigger

**SKL-2 · High**

1. Read the name and description in isolation. Compare them with neighboring skills that might compete for the same request.
2. Describe the user intent and boundary in plain language. Retest the closest competing prompts.

## Build a Small Trigger Prompt Set

**SKL-3 · High**

1. Adapt the [trigger set](../templates/skill-triggers-starter.csv). Include explicit calls, paraphrases, near misses and unrelated tasks.
2. Run each in a fresh session with competing skills enabled. Count missed and unwanted activations separately. Report explicit calls apart from implicit selection.

## Assert on the Trace and the Artifacts

**SKL-4 · Blocker**

1. Inspect the actual skill load event and references opened. Compare files and working state before and after.
2. Record activation, route and task success separately. If selection is invisible, mark it unverified.

## Grade Style with a Structured Rubric

**SKL-5 · Medium**

1. Translate conventions into observable criteria such as required headings, example quality or naming. Use automated checks where possible.
2. Score a blinded sample using the [rubric](../templates/rubric-schema.json). Cite evidence for each judgment and keep required failures visible.

## Budget Commands, Tokens and Repository Cleanliness

**SKL-6 · Medium**

1. Record initial repository state, allowed paths and limits on commands, elapsed time and tokens.
2. Review the diff including untracked files. Flag unrelated edits and report any limit exceeded.

## Test this pack

Run the 18 [example requests](../templates/skill-triggers-starter.csv) without showing the agent the expected answers. Compare the first guide opened with `first_guide`. A blank means the skill should stay inactive. For t-17, check that the response stays within GRD-5. Record off-topic guides opened as well as missed routes.
