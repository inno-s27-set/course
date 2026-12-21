---
status: open
iteration: S27
owner: Exam coordinator
likelihood: medium
impact: high
---

# RISK-013 · Repair candidates give away the diagnosis

With all patches visible at startup, a student may match a code pattern or replay the reported case and receive credit without distinguishing causes.

## Likelihood

The [initial repository](../../assessment/exam.md#lab-10) contains the solution candidates.
No shortcut trial has established whether the rubric catches this.

## Impact

An apparent demonstration could inflate [TOS-001](../../threshold-of-success/tos/TOS-001.md) and leave an unsupported pass under [TOS-002](../../threshold-of-success/tos/TOS-002.md).

## Response to test

### Review trigger

Review before each incident release.
Flag a passing walkthrough with no competing prediction or distinguishing observation.

### Prevention

Use an unseen change and require alternatives that agree on the reported case but diverge elsewhere.

### If triggered

Replace revealing candidates or trial staged release, counting the extra handoff against [CON-008](../../constraints/con/CON-008.md).

### Verification

Give staff the patches first and try the shortcut.
Then observe beginners justifying two causes and checking a new case on a fresh incident.

### Remaining exposure

Even sound justification cannot prove unaided discovery of the original fault.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-95.
