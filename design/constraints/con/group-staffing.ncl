{
  id = "CON:group-staffing",
  key = "group-staffing",
  title = "Group staffing",
  topic = "Time and staffing",
  status = "active",
  origin = "given",
  body = m%"
    SET has ten groups of 25 students with one TA per group.
    The [distribution across time slots](../../assumptions/asm/group-schedule.md) remains provisional.

    See [defense capacity](defense-capacity.md).
  "%,
} | (import "../constraint.ncl")
