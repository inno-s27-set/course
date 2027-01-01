{
  key = "keep-labs-self-contained",
  title = "Keep each lab’s student files in its own directory",
  status = "Accepted",
  introduction = m%"
    Accepted on 23 December 2026 as part of the [private labs layout](private-labs-repository.md).
    Each `lab-NN/` directory owns its application code, requirements, instructions, configuration, dependencies, fixtures, checks and patches.
  "%,
  sections = [
    {
      heading = "Why copy even identical files?",
      text = m%"
        Sharing files across labs would make common corrections easier.
        It could also give an earlier lab commands for a newer version or remove a deliberate fault.
        Keep [student guidance](../../labs/README.md#ownership) with the software it describes.
        No lab imports files from another lab, a shared directory or a common application baseline.

        Instructors can validate and [export a lab](../../labs/lifecycle.md#prepare-and-publish-a-lab) using that directory alone as the source of student files.
        Copies can drift, so instructors must [apply corrections selectively](../../labs/lifecycle.md#selective-corrections) and test each affected copy.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Use the [release rehearsal](../../labs/lifecycle.md#release-rehearsals) to check that a correction reaches exactly the intended labs.
        If a common fix repeatedly erases intended differences or misses affected copies, review which files each lab maintains.
      "%,
    },
  ],
} | (import "../decision.ncl")
