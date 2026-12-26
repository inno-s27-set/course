{
  id = "RISK:command-following",
  key = "command-following",
  title = "Students follow commands without choosing evidence",
  status = "open",
  iteration = "S27",
  owner = "Lab instructor",
  likelihood = "high",
  impact = "high",
  event = "Nested instructions and long command lists may encourage copying, leaving students unable to select a check when the symptom changes.",
  likelihood-reason = m%"
    [PP:ungrouped-poe-commands](../../pain-points/pp/ungrouped-poe-commands.md), [PP:nested-instructions](../../pain-points/pp/nested-instructions.md) and [PP:tool-recall](../../pain-points/pp/tool-recall.md) report navigation and recall problems.
    Under [ASM:prior-tool-experience](../../assumptions/asm/prior-tool-experience.md) repeated guided success may conceal dependence.
  "%,
  impact-reason = m%"
    Students can complete practice yet fail the independent evidence choice in [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).
    Relearning commands also consumes [CON:tool-learning-time](../../constraints/con/tool-learning-time.md) time.
  "%,
  review-trigger = m%"
    Review at each transition to independent practice.
    Flag a student who can replay the recipe but cannot name a discriminating observation.
  "%,
  prevention = m%"
    Group commands by purpose and show a running quality check with an explicit criterion.
    [PP:missing-quality-test-examples](../../pain-points/pp/missing-quality-test-examples.md) motivates testing that example with SWP staff.
  "%,
  contingency = "Teach the missed operation separately, then remove tool names from a new prompt.",
  verification = "Record the chosen observation, prediction, adapted check and interpretation on a fresh case, separating prompted attempts from unaided ones.",
  remaining-exposure = "Recognizing a tool name or one familiar fixture says little about transfer.",
  next-review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-93.
  "%,
} | (import "../risk.ncl")
