{
  id = "CDR:private_labs_repository",
  key = "private_labs_repository",
  title = "Keep self-contained labs in one private repository",
  status = "Accepted",
  introduction = m%"
    Accepted on 23 December 2026.
    Supersedes [CDR:independent_lab_histories](independent_lab_histories.md).
  "%,
  sections = [
    {
      heading = "Decision",
      text = m%"
        Pin one private repository as the `labs/` course submodule.
        Instructors need the [pinned checkout](../../labs/lifecycle.md#instructor-checkout) to author and validate weekly plans and generate weekly reports.
        Students can read the generated materials and use published labs without private access.
        Keep each lab in a separate `lab-NN/` directory on the same branch.
        Each directory owns all its application code, requirements, instructions, configuration, dependencies, fixtures, checks and patches.
        Even identical files are independent copies.
        No lab imports files from another lab, a shared directory or a common application baseline.

        Course tooling may validate and export any lab using that directory alone as the source of student files.
        [Publish each lab separately](../../labs/lifecycle.md#prepare-and-publish-a-lab) with its own Git history.
        Students can fork any week without completing an earlier lab.
      "%,
    },
    {
      heading = "Why this layout",
      text = m%"
        The previous trial gave each lab its own private history, permissions and course pin.
        A correction spanning several labs required coordinating several commits and updating several pins.
        One repository lets instructors review and commit all affected copies together.
        Publication already creates an independent starting point for each week.

        Students start from the README in their fork.
        Keeping [student guidance with each lab](../../labs/README.md#ownership) lets instructors tailor setup and troubleshooting to that week’s software and level of support.
        A later edit to shared instructions could otherwise leave an earlier fork with commands for a different version.
        Instructors can compare copies and [apply corrections selectively](../../labs/lifecycle.md#selective-corrections).
      "%,
    },
    {
      heading = "Consequences",
      text = m%"
        Instructors with repository access can read every lab.
        The course pins one snapshot of all ten directories.
        Record the exact private commit and directory for each release so earlier labs can still be reproduced and corrected independently.
        A correction applies only to the copies instructors explicitly edit and test.
        Copies can drift, and deliberate differences must survive such edits.
      "%,
    },
    {
      heading = "Revisit when",
      text = "Reconsider separate repositories if instructors need access restricted by week or if a release rehearsal cannot reproduce an earlier lab while later weeks advance.",
    },
  ],
} | (import "../decision.ncl")
