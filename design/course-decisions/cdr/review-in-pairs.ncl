{
  key = "review-in-pairs",
  title = "Require students to author and review pull requests",
  status = "Review frequency unresolved",
  introduction = "Students practise [both sides of a review](../../../students/labs.md#take-both-roles) in their [individual practice forks](use-practice-forks.md).",
  sections = [
    {
      heading = "Decision",
      text = m%"
        Protect `main` against direct pushes and require an approving review before merge.
        The [handoff](https://github.com/inno-s27-set/course/blob/41a55d0001a4e49c21830c2183d8ea3127700e36/design/handoff.md#peer-review-and-access-to-agents) calls for both roles in every exercise.
        Each student opens a pull request (PR) and asks their neighbor to approve it.
        In turn, each reviews the neighbor’s PR and approves it when ready.
        Put the minimum acceptance criteria in the PR template.
        Students inspect the diff and discuss evidence.
        No required task asks them to execute a peer’s submission.

        A demonstration by the TA would take less time but would leave students without practice making an approval decision.
        Approvals show participation, while the quality of the discussion remains unobserved.
        Allow [replacement reviewers](../../../students/labs.md#when-a-partner-is-absent-or-still-working) so an absent or delayed partner need not block a merge.
      "%,
    },
    {
      heading = "What the current rules verify",
      text = m%"
        The [verification procedure](../../assessment/assessment.md#automatic-peer-review-verification) tracks approval given and received per lab.
        That suffices for the review part of [early departure](../../assessment/assessment.md#attendance-and-early-departure) but cannot establish that every exercise received review.
        The [effect on grades](grade-lab-results.md#peer-review-and-ci) also needs resolution.

        Rehearse a multi-exercise lab with a replacement reviewer.
        Check whether the site can identify every required approval and whether both students can finish within the [review allowance](../../views/workload.md#student-minutes-by-week).
        If either fails, reconsider the frequency before requiring evidence for each exercise.
      "%,
    },
  ],
} | (import "../decision.ncl")
