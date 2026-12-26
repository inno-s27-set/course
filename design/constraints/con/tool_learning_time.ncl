{
  id = "CON:tool_learning_time",
  key = "tool_learning_time",
  title = "Time to learn required tools",
  topic = "Students and outcomes",
  status = "active",
  origin = "derived",
  body = m%"
    Students must be able to learn the required tools within the [course workload](course_workload.md), starting from their [prior coursework](entry_skills.md) and [expected tool experience](../../assumptions/asm/prior_tool_experience.md).

    See [what to teach first](../../course-decisions/cdr/evaluate_supplied_repairs.md#what-to-teach-first).
  "%,
} | (import "../constraint.ncl")
