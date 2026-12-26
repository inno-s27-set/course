{
  id = "CON:tool-learning-time",
  key = "tool-learning-time",
  title = "Time to learn required tools",
  topic = "Students and outcomes",
  status = "active",
  origin = "derived",
  body = m%"
    Students must be able to learn the required tools within the [course workload](course-workload.md), starting from their [prior coursework](entry-skills.md) and [expected tool experience](../../assumptions/asm/prior-tool-experience.md).

    See [what to teach first](../../course-decisions/cdr/evaluate-supplied-repairs.md#what-to-teach-first).
  "%,
} | (import "../constraint.ncl")
