{
  id = "CON:course_workload",
  key = "course_workload",
  title = "Course workload",
  topic = "Time and staffing",
  status = "active",
  origin = "given",
  body = m%"
    Three credits provide 108 academic hours of 45 minutes, or 81 clock hours.
    Ten 90-minute lectures and eleven 180-minute labs use 48 hours, including quizzes and defenses.
    That leaves 33 hours for all independent work.

    In weeks 1–10, each week has one lecture and one lab.
    Both use the week number, so lecture 1 pairs with lab 1 and the sequence continues through lecture 10 and lab 10.
    [Lab 0](../../curriculum/weeks.md#lab-0-and-the-first-meeting) is setup work for week 1.
    Week 11 has only lab 11, reserved for individual defenses.
  "%,
} | (import "../constraint.ncl")
