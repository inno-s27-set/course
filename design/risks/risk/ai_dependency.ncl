{
  id = "RISK:ai_dependency",
  key = "ai_dependency",
  title = "Required work assumes access to AI",
  status = "open",
  iteration = "S27",
  owner = "Lab instructor",
  likelihood = "medium",
  impact = "high",
  event = "If examples omit steps that authors delegated, beginners without an agent may need extra time or hints to finish independently.",
  likelihood_reason = m%"
    [ASM:prior_tool_experience](../../assumptions/asm/prior_tool_experience.md) leaves prior skill uncertain.
    The [free access concern](../../pain-points/README.md#risk-review) establishes no actual service shortage.
  "%,
  impact_reason = m%"
    An essential step requiring AI breaches [CON:feasibility_without_ai](../../constraints/con/feasibility_without_ai.md).
    Reliance on hints can also leave students unable to choose evidence independently for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
    Buying access cannot resolve [CON:ai_assistance](../../constraints/con/ai_assistance.md), and extra preparation can exceed the 33 independent hours in [CON:course_workload](../../constraints/con/course_workload.md).
  "%,
  review_trigger = m%"
    Review before releasing each required activity.
    Flag a missing unaided step, an overrun or extra preparation concentrated among beginners without prior agent access.
  "%,
  prevention = "Supply syntax references and complete examples for mechanics while leaving evidence selection open.",
  contingency = "Replace the missing example, simplify the fixture or remove incidental work and repeat on a new case.",
  verification = m%"
    Use the [timed exercise](../../delivery/independent-work.md#timed-exercise) with AI disabled.
    Compare elapsed and unfinished work by prior access and entry skill, including lookup, retries and help, against each activity budget.
  "%,
  remaining_exposure = m%"
    Prior access and experience may coincide.
    Timing differences alone cannot establish a cause.
  "%,
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-93.
  "%,
} | (import "../risk.ncl")
