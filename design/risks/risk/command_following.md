---
status: open
iteration: "S27"
owner: "Lab instructor"
likelihood: high
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/command_following.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:command_following · Students follow commands without choosing evidence

Nested instructions and long command lists may encourage copying, leaving students unable to select a check when the symptom changes.

## Likelihood

[PP:ungrouped_poe_commands](../../pain-points/pp/ungrouped_poe_commands.md), [PP:nested_instructions](../../pain-points/pp/nested_instructions.md) and [PP:tool_recall](../../pain-points/pp/tool_recall.md) report navigation and recall problems.
Under [ASM:prior_tool_experience](../../assumptions/asm/prior_tool_experience.md) repeated guided success may conceal dependence.

## Impact

Students can complete practice yet fail the independent evidence choice in [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
Relearning commands also consumes [CON:tool_learning_time](../../constraints/con/tool_learning_time.md) time.

## Response to test

### Review trigger

Review at each transition to independent practice.
Flag a student who can replay the recipe but cannot name a discriminating observation.

### Prevention

Group commands by purpose and show a running quality check with an explicit criterion.
[PP:missing_quality_test_examples](../../pain-points/pp/missing_quality_test_examples.md) motivates testing that example with SWP staff.

### If triggered

Teach the missed operation separately, then remove tool names from a new prompt.

### Verification

Record the chosen observation, prediction, adapted check and interpretation on a fresh case, separating prompted attempts from unaided ones.

### Remaining exposure

Recognizing a tool name or one familiar fixture says little about transfer.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-93.
