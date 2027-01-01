{
  key = "design-investigations",
  title = "Reduce guidance as students practise each operation",
  status = "Current lab design",
  introduction = "Design [practice labs](../../delivery/rehearsal.md#investigation-structure) so a typical prepared student can finish in class.",
  sections = [
    {
      heading = "When to give help",
      text = m%"
        Guide each new operation, even late in the course.
        [Reduce diagnostic prompts](../../delivery/reference.md#reducing-guidance-within-and-across-labs) within and across labs as students practise.
        Leave the operation and target for the student to choose on a changed case.
        Keep routine setup instructions, syntax references and optional help available.

        Removing all guidance on a fixed date would leave students learning new tools while diagnosing a failure.
        Prescribing every command would let them [finish without choosing evidence](../../risks/risk/command-following.md).
      "%,
    },
    {
      heading = "How much to include",
      text = m%"
        Mix independent failures with short chains where one repair reveals another symptom.
        Keep a chain inside one exercise so students can still [start each exercise independently](../../labs/README.md#exercise-layout).
        Provide a reset or snapshot if the next exercise needs an intermediate state.

        Choose the number of exercises from the [weekly time budget](../../views/workload.md#student-minutes-by-week).
        [Q135](../../handoff.md#q135--investigations-per-lab) estimated two or three investigations per lab in weeks 2–9.
        Use that estimate for planning investigations and time the exercises separately.
        Time the full attempt, including waits, review, reporting and verification.
        If beginners run out of time, [cut incidental work and retest](../../delivery/rehearsal.md#practice-budget) before dropping the independent decision or its verification.
      "%,
    },
  ],
} | (import "../decision.ncl")
