{
  key = "maintain-course-documentation",
  title = "Have staff maintain the requirements and architecture records",
  status = "Current teaching scope",
  introduction = m%"
    Students use [course documentation](../../curriculum/overview.md#sandbox-and-sources-of-truth) as the authority for intended behavior.
    Staff maintain it and explicitly flag any artifact students should question, including a test or a patch.
  "%,
  sections = [
    {
      heading = "Why give students a trusted reference?",
      text = m%"
        Writing the records would give students practice specifying a system.
        If students set their own requirements, two students could judge the same behavior against different rules.
        A common reference lets them explain why a passing test still misses a violation.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Show a [requirement changing between releases](../../delivery/evaluate-evidence.md#instructor-example--a-requirement-changes) in the lab repositories.
        Ask students to trace the rule to the applicable test without having to update the records.
        If they cannot tell which rule applies or which artifact they should question, review the release history and the exercise brief.
      "%,
    },
  ],
} | (import "../decision.ncl")
