{
  id = "RISK:ta_queues",
  key = "ta_queues",
  title = "TA queues displace checks and help",
  status = "open",
  iteration = "S27",
  owner = "Lab instructor",
  likelihood = "high",
  impact = "high",
  event = "When scheduled visits coincide with technical problems, one TA may miss timely requests and carry unfinished work into later sessions.",
  likelihood_reason = m%"
    [CON:group_staffing](../../constraints/con/group_staffing.md) gives one TA for 25 students.
    The [workload study](../../studies/ta-workload/README.md) identifies competing demands but supplies no observed wait times.
  "%,
  impact_reason = m%"
    A student waiting for technical help may lose the chance to practise the independent investigation required by [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
    Repeated waits cut into [CON:investigation_time](../../constraints/con/investigation_time.md) and unresolved checks may delay a lab pass or consume defense time.
  "%,
  review_trigger = m%"
    Review during labs 2–9 and weekly marking.
    Flag unserved requests at departure or quiz processing that consumes the next support period.
  "%,
  prevention = "Compare the current two periods with the three-period proposal, stagger visits and budget quiz entry separately.",
  contingency = "Log timely requests, schedule make-ups outside defense slots and reduce peak visits or request cover.",
  verification = "Measure actual waits, missed visits and retries in a busy group and time entry and verification for 25 papers separately.",
  remaining_exposure = "Shared TA assignments under [ASM:group_schedule](../../assumptions/asm/group_schedule.md) can remove apparent spare time.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-25 for scheduling, TASK-93 for observed waits and TASK-94 for quiz processing.
  "%,
} | (import "../risk.ncl")
