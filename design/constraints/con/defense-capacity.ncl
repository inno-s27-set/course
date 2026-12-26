{
  id = "CON:defense-capacity",
  key = "defense-capacity",
  title = "Defense capacity",
  topic = "Time and staffing",
  status = "active",
  origin = "derived",
  body = m%"
    With [one defense session](exam-timetable.md) and no guaranteed early volunteers, each TA must be able to assess [all 25 students](group-staffing.md) in [180 minutes](course-workload.md) or receive extra capacity.
    See the [defense calculation](../../assessment/exam.md#defense-capacity).
  "%,
} | (import "../constraint.ncl")
