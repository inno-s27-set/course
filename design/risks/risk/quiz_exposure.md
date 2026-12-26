---
status: open
iteration: "S27"
owner: "Quiz coordinator"
likelihood: medium
impact: medium
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/quiz_exposure.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:quiz_exposure · Later groups receive exposed quiz sets

If the generator changes order alone, earlier groups may reveal entire papers and later marks may reflect recall of shared answers.

## Likelihood

[PP:limited_test_variants](../../pain-points/pp/limited_test_variants.md) reports eight earlier combinations.
[ASM:group_schedule](../../assumptions/asm/group_schedule.md) and [ASM:undisclosed_help](../../assumptions/asm/undisclosed_help.md) leave actual overlap and sharing uncertain.

## Impact

Exposure compromises comparable quiz conditions under [CON:consistent_delivery](../../constraints/con/consistent_delivery.md).
A reserve set can limit the affected sittings.

## Response to test

### Review trigger

Review when assigning variants and before each later sitting.
Flag identical unordered item sets across time slots or a disclosed question.

### Prevention

Compare item IDs across actual papers and reserve equivalent alternatives for later groups.

### If triggered

Replace exposed sets and refer completed affected sittings for a common review.

### Verification

Generate the full roster including make-ups, compare overlap ignoring order and have reviewers check equivalent coverage and difficulty.

### Remaining exposure

Distinct sets can still share decisive items.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-94.
