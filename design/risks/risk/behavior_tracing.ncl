{
  id = "RISK:behavior_tracing",
  key = "behavior_tracing",
  title = "Students cannot trace ordinary behavior",
  status = "open",
  iteration = "S27",
  owner = "Lab instructor",
  likelihood = "high",
  impact = "high",
  event = "If the application hides the rule or configuration, beginners may misread a normal vote change and diagnose the wrong component.",
  likelihood_reason = m%"
    [PP:debugging_information](../../pain-points/pp/debugging_information.md), [PP:system_understanding](../../pain-points/pp/system_understanding.md) and [PP:overlooked_configuration](../../pain-points/pp/overlooked_configuration.md) report gaps in debugging, understanding and configuration.
    [ASM:prior_tool_experience](../../assumptions/asm/prior_tool_experience.md) makes several unfamiliar layers plausible.
  "%,
  impact_reason = "Without a reliable comparison students cannot justify a cause under [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) or use the system as intended under [CON:system_complexity](../../constraints/con/system_complexity.md).",
  review_trigger = m%"
    Review after HTTP and SQL practice and before introducing a fault.
    Flag an incorrect prediction or the first boundary a student cannot cross without help.
  "%,
  prevention = m%"
    Use the limited voting rule under evaluation, a short architecture map and a visible configuration change.
    Check the working build first.
  "%,
  contingency = "Simplify the path, demonstrate the missing connection and postpone the incident until students can trace a fresh change.",
  verification = m%"
    Ask for both counts, the request, stored choice and effect of one setting without hints.
    Record where each trace stops.
  "%,
  remaining_exposure = m%"
    [PP:missing_architecture_examples](../../pain-points/pp/missing_architecture_examples.md) concerns SWP documentation.
    A successful trace cannot establish that students can document an architectural decision.
  "%,
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-93.
  "%,
} | (import "../risk.ncl")
