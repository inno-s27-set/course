---
status: open
iteration: "S27"
owner: "Lab instructor"
likelihood: high
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/behavior_tracing.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:behavior_tracing · Students cannot trace ordinary behavior

If the application hides the rule or configuration, beginners may misread a normal vote change and diagnose the wrong component.

## Likelihood

[PP:debugging_information](../../pain-points/pp/debugging_information.md), [PP:system_understanding](../../pain-points/pp/system_understanding.md) and [PP:overlooked_configuration](../../pain-points/pp/overlooked_configuration.md) report gaps in debugging, understanding and configuration.
[ASM:prior_tool_experience](../../assumptions/asm/prior_tool_experience.md) makes several unfamiliar layers plausible.

## Impact

Without a reliable comparison students cannot justify a cause under [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) or use the system as intended under [CON:system_complexity](../../constraints/con/system_complexity.md).

## Response to test

### Review trigger

Review after HTTP and SQL practice and before introducing a fault.
Flag an incorrect prediction or the first boundary a student cannot cross without help.

### Prevention

Use the limited voting rule under evaluation, a short architecture map and a visible configuration change.
Check the working build first.

### If triggered

Simplify the path, demonstrate the missing connection and postpone the incident until students can trace a fresh change.

### Verification

Ask for both counts, the request, stored choice and effect of one setting without hints.
Record where each trace stops.

### Remaining exposure

[PP:missing_architecture_examples](../../pain-points/pp/missing_architecture_examples.md) concerns SWP documentation.
A successful trace cannot establish that students can document an architectural decision.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-93.
