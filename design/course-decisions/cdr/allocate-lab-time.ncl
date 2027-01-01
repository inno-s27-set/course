{
  key = "allocate-lab-time",
  title = "Reserve most of lab 1 for setup and recovery",
  status = "Provisional schedule",
  introduction = m%"
    Keep [advance preparation](../../curriculum/overview.md#delivery-constraints) optional.
    Students can start setting up their laptops with staff present in lab 1.
  "%,
  sections = [
    {
      heading = "Lab time",
      text = m%"
        Requiring setup before class would free time for investigation but leave students to resolve installation failures alone.
        The [earlier setup report](../../pain-points/pp/setup-delays.md) gives a reason to allow time for recovery without telling us how much to reserve.
        Under the [course budget](../../constraints/con/course-workload.md), the current allocation leaves [800 minutes of investigation](../../constraints/con/investigation-time.md) across labs 2–9.
        Use those minutes to [size the practice work](fit-practice-in-class.md).

        For the exam sessions, check [the last quiz’s effect on investigation time](schedule-opening-quizzes.md) and [defense capacity with outstanding checkpoint defenses](live-defense.md#revisit-when).
      "%,
    },
    {
      heading = "Proposed Python diagnostic",
      text = m%"
        The [handoff](https://github.com/inno-s27-set/course/blob/41a55d0001a4e49c21830c2183d8ea3127700e36/design/handoff.md#quiz-format-and-timing) calls for a Python placement quiz at the start of lab 1.
        It could reveal [prior experience](../../assumptions/asm/prior-tool-experience.md), but the [current schedule](../../views/workload.md#student-minutes-by-week) allocates all 180 minutes to exercises.
        Its duration and grading status remain unresolved.
        The [best-eight calculation](../../assessment/assessment.md#quiz-weights) excludes this proposed diagnostic.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Time setup on [different laptops](../../risks/risk/laptop-differences.md) with [concurrent downloads](../../risks/risk/concurrent-downloads.md).
        If students cannot finish in the reserved time, revisit the allowance before adding a diagnostic.
        Rehearse repeat starts separately to check how much [individual practice](../../threshold-of-success/tos/cohort-attainment.md) remains.
      "%,
    },
  ],
} | (import "../decision.ncl")
