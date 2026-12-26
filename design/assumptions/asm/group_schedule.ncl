{
  id = "ASM:group_schedule",
  key = "group_schedule",
  title = "Group time slots and TA assignments",
  status = "unverified",
  claim = m%"
    The ten groups will likely meet across four or five time slots.
    A TA may teach two groups at different times.
  "%,
  basis = "The [group staffing](../../constraints/con/group_staffing.md) is known, but the distribution across time slots is provisional.",
  check = "Compare the published timetable with TA assignments.",
  design_implications = "Update [quiz variant planning](../../assessment/assessment.md) and the [exam schedule](../../constraints/con/exam_timetable.md) if groups share staff or start at different times.",
  evidence = "No verification result recorded.",
} | (import "../assumption.ncl")
