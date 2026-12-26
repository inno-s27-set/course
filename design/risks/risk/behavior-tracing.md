---
status: open
iteration: "S27"
owner: "Lab instructor"
likelihood: high
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/behavior-tracing.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:behavior-tracing · Students cannot trace ordinary behavior

If the application hides the rule or configuration, beginners may misread a normal vote change and diagnose the wrong component.

## Likelihood

[PP:debugging-information](../../pain-points/pp/debugging-information.md), [PP:system-understanding](../../pain-points/pp/system-understanding.md) and [PP:overlooked-configuration](../../pain-points/pp/overlooked-configuration.md) report gaps in debugging, understanding and configuration.
[ASM:prior-tool-experience](../../assumptions/asm/prior-tool-experience.md) makes several unfamiliar layers plausible.

## Impact

Without a reliable comparison students cannot justify a cause under [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md) or use the system as intended under [CON:system-complexity](../../constraints/con/system-complexity.md).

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

[PP:missing-architecture-examples](../../pain-points/pp/missing-architecture-examples.md) concerns SWP documentation.
A successful trace cannot establish that students can document an architectural decision.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-93.
