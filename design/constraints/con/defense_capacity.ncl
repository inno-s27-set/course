{
  id = "CON:defense_capacity",
  key = "defense_capacity",
  title = "Defense capacity",
  topic = "Time and staffing",
  status = "active",
  origin = "derived",
  body = m%"
    With [one defense session](exam_timetable.md) and no guaranteed early volunteers, each TA must be able to assess [all 25 students](group_staffing.md) in [180 minutes](course_workload.md) or receive extra capacity.
    See the [defense calculation](../../assessment/exam.md#defense-capacity).
  "%,
} | (import "../constraint.ncl")
