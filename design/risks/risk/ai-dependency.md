---
status: open
iteration: "S27"
owner: "Lab instructor"
likelihood: medium
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/ai-dependency.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:ai-dependency · Required work assumes access to AI

If examples omit steps that authors delegated, beginners without an agent may need extra time or hints to finish independently.

## Likelihood

[ASM:prior-tool-experience](../../assumptions/asm/prior-tool-experience.md) leaves prior skill uncertain.
The [free access concern](../../pain-points/README.md#risk-review) establishes no actual service shortage.

## Impact

An essential step requiring AI breaches [CON:feasibility-without-ai](../../constraints/con/feasibility-without-ai.md).
Reliance on hints can also leave students unable to choose evidence independently for [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).
Buying access cannot resolve [CON:ai-assistance](../../constraints/con/ai-assistance.md), and extra preparation can exceed the 33 independent hours in [CON:course-workload](../../constraints/con/course-workload.md).

## Response to test

### Review trigger

Review before releasing each required activity.
Flag a missing unaided step, an overrun or extra preparation concentrated among beginners without prior agent access.

### Prevention

Supply syntax references and complete examples for mechanics while leaving evidence selection open.

### If triggered

Replace the missing example, simplify the fixture or remove incidental work and repeat on a new case.

### Verification

Use the [timed exercise](../../delivery/independent-work.md#timed-exercise) with AI disabled.
Compare elapsed and unfinished work by prior access and entry skill, including lookup, retries and help, against each activity budget.

### Remaining exposure

Prior access and experience may coincide.
Timing differences alone cannot establish a cause.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-93.
