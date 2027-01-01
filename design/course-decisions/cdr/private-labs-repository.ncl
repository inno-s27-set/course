{
  key = "private-labs-repository",
  title = "Keep all lab sources in one private repository",
  status = "Accepted",
  introduction = m%"
    Accepted on 23 December 2026.
    Supersedes [CDR:independent-lab-histories](independent-lab-histories.md).
  "%,
  sections = [
    {
      heading = "Why one repository?",
      text = m%"
        The previous trial gave each lab its own private history, permissions and course pin.
        A correction spanning several labs required coordinating several commits and updating several pins.
        Pin one private repository as the `labs/` course submodule, with one [self-contained directory per lab](keep-labs-self-contained.md) on the same branch.
        Instructors can review and commit changes to all affected labs together.
      "%,
    },
    {
      heading = "Consequences",
      text = m%"
        Instructors need the [pinned checkout](../../labs/lifecycle.md#instructor-checkout) to author and validate weekly plans and generate weekly reports.
        They can read all ten labs.
        Students can read the generated materials and use [published labs](use-practice-forks.md) without private access.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Record the exact private commit and directory for each release.
        Reconsider separate repositories if instructors need access restricted by week or if a [release rehearsal](../../labs/lifecycle.md#release-rehearsals) cannot reproduce an earlier lab while later weeks advance.
      "%,
    },
  ],
} | (import "../decision.ncl")
