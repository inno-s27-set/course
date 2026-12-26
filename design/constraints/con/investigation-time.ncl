{
  id = "CON:investigation-time",
  key = "investigation-time",
  title = "Setup and investigation time",
  topic = "Time and staffing",
  status = "active",
  origin = "derived",
  body = m%"
    Under the [current lab allocation](../../course-decisions/cdr/allocate-lab-time.md#lab-time), labs 2–9 provide 100 minutes each for investigation, repair and verification.
    Teaching another tool within those 800 minutes reduces practice time.

    [Earlier setup delays](../../pain-points/pp/setup-delays.md) illustrate how practice time could shrink.
    The allocation above comes from the timetable, with no measured historical loss available.
  "%,
} | (import "../constraint.ncl")
