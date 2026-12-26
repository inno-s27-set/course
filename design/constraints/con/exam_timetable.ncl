{
  id = "CON:exam_timetable",
  key = "exam_timetable",
  title = "Quiz and exam timetable",
  topic = "Time and staffing",
  status = "active",
  origin = "derived",
  body = m%"
    Given the [session length](course_workload.md) and [quiz schedule](../../course-decisions/cdr/CDR-004.md#lab-time), lab 10 has 165 minutes left for instructions, startup, investigation and submission.
    The lab 11 defense session still needs timetable confirmation.
  "%,
} | (import "../constraint.ncl")
