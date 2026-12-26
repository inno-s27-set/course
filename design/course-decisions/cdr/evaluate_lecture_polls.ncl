{
  id = "CDR:evaluate_lecture_polls",
  key = "evaluate_lecture_polls",
  title = "Evaluate Lecture Polls as the teaching application",
  status = "Application suitability under evaluation",
  introduction = m%"
    Selected for evaluation on 20 December 2026.
    Suitability for the course remains open.
  "%,
  sections = [
    {
      heading = "Why change the project?",
      text = m%"
        To assess [how students investigate faults and evaluate repairs](../../competencies/README.md), students need to know the application well enough to recognize unexpected behavior.
        Given [expected starting skills](../../assumptions/asm/prior_tool_experience.md), teaching the tools leaves little [practice time](../../constraints/con/investigation_time.md) for learning an unfamiliar product.
        Compare applications by how much students must learn before they can predict a result and trace it across components.
      "%,
    },
    {
      heading = "Teaching project",
      text = m%"
        To test whether [students can understand the system](../../constraints/con/system_complexity.md), evaluate [Lecture Polls](../../labs/README.md).
        A teacher opens and closes a question.
        Students vote and may change their choice while voting is open.
        Only the latest choice counts.
        After closure students can see results, and only the owner can manage the poll.
        Start with seeded users and page refreshes.
        Defer live updates, registration and external integrations.

        Use [independent variants](../../labs/README.md#exercise-layout) to isolate Python rules, storage or HTTP as students learn to inspect them.
        Keep one traceable path from browser through API and service to SQL in the [full pilot](../../delivery/full-pilot.md).
        Retain staging exercises for deployment, persistence and networking.
      "%,
    },
    {
      heading = "Alternative considered",
      text = m%"
        The alternative combines editor integration, workspaces, submission processing and instructor workflows.
        Learning those workflows could consume much of a first-year student’s investigation time.
        Reuse the skill of comparing stored records with a displayed count, but change the question.
        Counting distinct voters can confirm the total while missing a vote credited to the wrong choice.
        Lecture Polls keeps the first investigation within a single voting rule.
        The cost is that we need to [adapt the earlier teaching plan](../../curriculum/weeks.md) and recheck its workload estimates.
      "%,
    },
    {
      heading = "S27 review",
      text = "The narrow voting rule aims to reduce [RISK:behavior_tracing](../../risks/risk/behavior_tracing.md) so students can trace a familiar action before diagnosing an incident for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).",
    },
    {
      heading = "Revisit when",
      text = m%"
        Before introducing a defect, use [QR-001](https://github.com/inno-s27-set/lecture-polls/blob/c9abcabf742fa22be09de17c868f60945cea159d/docs/quality-requirements/QR-001.md) to check whether students can predict the vote counts after a changed vote and trace the request to the stored state without hints.
        If they can predict the result but lose the trace, review where the implementation obscures the voting rule.
        If students still need hints after simplifying the trace, reconsider the application before using it for the [exam incident](staff_prepared_incident.md).
      "%,
    },
  ],
} | (import "../decision.ncl")
