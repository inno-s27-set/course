{
  id = "CDR:independent_lab_histories",
  key = "independent_lab_histories",
  title = "Prepare labs with independent histories",
  status = "Superseded by CDR:private_labs_repository",
  introduction = m%"
    Selected for a release trial on 22 December 2026.
    Superseded by [CDR:private_labs_repository](private_labs_repository.md) on 23 December 2026.
  "%,
  sections = [
    {
      heading = "Decision",
      text = m%"
        Give each private lab its own repository and history.
        Reuse the existing private Lecture Polls repository for Week 7 because its changed-vote investigation uses the browser, HTTP and SQL layers together.
        Keep its existing history.
        Start subsequent repositories independently with only the files each investigation needs.
        Publish each lab separately for [student forks](../../delivery/collaboration.md#set-up-a-fresh-fork-for-each-lab).

        Group labs by the paths that should match byte for byte at their tested revisions.
        Any participating lab can originate a correction.
        No lab serves as the permanent baseline.
        Start with the functional requirements where the same rules apply.
        Keep setup, fixtures and deliberate faults local unless explicitly shared.
        Review a path-limited diff for each correction and [check it in each affected lab](../../labs/lifecycle.md#prepare-and-publish-a-lab).
      "%,
    },
    {
      heading = "Alternatives and costs",
      text = m%"
        Branches from a common baseline would support merges but couple the labs to a shared history.
        Small independent repositories should make direct comparisons practical.
        Instructors must track drift explicitly and retest each affected lab.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        During the trial, propagate a requirement clarification to two labs and reproduce both original releases.
        If patches repeatedly conflict, review the shared file boundaries and the cost of maintaining copies.
      "%,
    },
  ],
} | (import "../decision.ncl")
