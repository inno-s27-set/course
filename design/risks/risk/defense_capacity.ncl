{
  id = "RISK:defense_capacity",
  key = "defense_capacity",
  title = "Lab 11 cannot accommodate every defense",
  status = "open",
  iteration = "S27",
  owner = "Exam coordinator",
  likelihood = "high",
  impact = "high",
  event = "With no guaranteed early volunteers, overruns or outstanding checks may force a TA to truncate or skip individual reasoning.",
  likelihood_reason = m%"
    [CON:defense_capacity](../../constraints/con/defense_capacity.md) allows 180 minutes for 25 students.
    With 30 minutes reserved, six minutes each uses all available slots.
    Eight minutes each would need 230 minutes including reserve.
  "%,
  impact_reason = m%"
    An unheard student may miss [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
    Passing one without evidence defeats [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md).
  "%,
  review_trigger = m%"
    Review before publishing the timetable and after each five defenses.
    Flag lost reasoning, exhausted reserve or a projected finish beyond 180 minutes.
  "%,
  prevention = "Protect the [five blocks](../../assessment/exam.md#lab-11-timing-sheet), verify assignments under [ASM:group_schedule](../../assumptions/asm/group_schedule.md) and reserve separate make-up capacity.",
  contingency = m%"
    Book another TA or session for overflow and interruptions.
    At eight minutes with reserve, move at least seven defenses to additional capacity.
  "%,
  verification = m%"
    Run all 25 with one TA and zero early volunteers.
    Time setup, prediction, check, explanation, scoring and transitions and confirm actual recovery bookings.
  "%,
  remaining_exposure = m%"
    The live defense addresses independence but adds this bottleneck.
    A single clean run cannot establish coverage on disruption days.
  "%,
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-97.
  "%,
} | (import "../risk.ncl")
