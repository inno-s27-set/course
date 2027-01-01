{
  key = "prepare-for-swp",
  title = "Teach every student to investigate a familiar system",
  status = "Current teaching scope",
  introduction = "SET prepares students for [different roles](../../constraints/con/swp-roles.md) on Software Project (SWP) teams that build customer products without routine technical guidance.",
  sections = [
    {
      heading = "What every student should be able to do",
      text = m%"
        Expect every student to perform routine operations, investigate common failures and explain engineering decisions in a familiar system.
        Use [past SWP tasks](../../curriculum/swp-evidence.md) to choose examples of responsibilities teams share across roles.
        For each [observable outcome](../../curriculum/overview.md#working-agreement-on-individual-proficiency), specify a level in the revised Bloom taxonomy and what the student must choose unaided.

        For [engineering decisions](../../curriculum/overview.md#engineering-decisions-and-tradeoffs), ask students to explain the problem, the chosen approach and a cost (Understand).
        Have them compare supplied alternatives against the same given criteria (Analyze).
        Leave independent technology selection for a customer project to SWP.
      "%,
    },
    {
      heading = "Tradeoff and review",
      text = m%"
        Choosing technologies from scratch would give students practice defining criteria, but would take time from [diagnosing failures and evaluating repairs](evaluate-supplied-repairs.md).
        A shared system lets every student practise tracing the same behavior, even if their teams later divide the work by specialty.

        Check [individual performance](../../threshold-of-success/tos/cohort-attainment.md) on a changed case.
        If students can name a preferred tool but cannot explain how a constraint changes the comparison, revise the practice.
        Revisit the boundary if [SWP tasks](../../curriculum/swp-evidence.md) require every entrant to select technologies independently.
      "%,
    },
  ],
} | (import "../decision.ncl")
