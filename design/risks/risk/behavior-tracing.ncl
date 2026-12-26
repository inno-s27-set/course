{
  id = "RISK:behavior-tracing",
  key = "behavior-tracing",
  title = "Students cannot trace ordinary behavior",
  status = "open",
  iteration = "S27",
  owner = "Lab instructor",
  likelihood = "high",
  impact = "high",
  event = "If the application hides the rule or configuration, beginners may misread a normal vote change and diagnose the wrong component.",
  likelihood-reason = m%"
    [PP:debugging-information](../../pain-points/pp/debugging-information.md), [PP:system-understanding](../../pain-points/pp/system-understanding.md) and [PP:overlooked-configuration](../../pain-points/pp/overlooked-configuration.md) report gaps in debugging, understanding and configuration.
    [ASM:prior-tool-experience](../../assumptions/asm/prior-tool-experience.md) makes several unfamiliar layers plausible.
  "%,
  impact-reason = "Without a reliable comparison students cannot justify a cause under [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md) or use the system as intended under [CON:system-complexity](../../constraints/con/system-complexity.md).",
  review-trigger = m%"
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
  remaining-exposure = m%"
    [PP:missing-architecture-examples](../../pain-points/pp/missing-architecture-examples.md) concerns SWP documentation.
    A successful trace cannot establish that students can document an architectural decision.
  "%,
  next-review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-93.
  "%,
} | (import "../risk.ncl")
