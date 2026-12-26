{
  id = "CDR:evaluate_supplied_repairs",
  key = "evaluate_supplied_repairs",
  title = "Prioritize diagnosis and evaluation of supplied repairs",
  status = "Current exam direction",
  introduction = "Current direction for SET.",
  sections = [
    {
      heading = "Decision",
      text = m%"
        Prioritize independent investigation and comparison of supplied patches in the exam.
        The [target competencies](../../competencies/README.md) define the expected performance for [reproduction](../../competencies/cmp/reproduce_discrepancy.md), [tracing](../../competencies/cmp/trace_behavior.md), [diagnosis](../../competencies/cmp/diagnose_discrepancy.md) and [repair evaluation](../../competencies/cmp/evaluate_repairs.md).

        The proposed exam also asks students to [judge compliance](../../competencies/cmp/judge_compliance.md) and [evaluate the checks themselves](../../competencies/cmp/evaluate_check.md).
        A weak check can pass on a correct system.
        Students need to explain when to improve the check, leave the implementation alone or reject every proposed repair.
      "%,
    },
    {
      heading = "Why supply competing repairs?",
      text = m%"
        Students will take [different roles in SWP](../../constraints/con/swp_roles.md).
        A teammate who reviews a change needs to judge its effects even when someone else wrote it.
        Use [past SWP tasks](../../curriculum/swp-evidence.md) to choose realistic examples of this shared responsibility.

        Writing a repair from scratch would also exercise implementation.
        Within the [available time](../../constraints/con/investigation_time.md), slower implementers might have little opportunity to compare explanations or test alternatives.
        Supplying competing patches gives every student a chance to expose a plausible mistake, even when several patches pass the reported example.
        The exam therefore provides limited evidence of a student's ability to write a repair from scratch.

        A passing check alone leaves [individual authorship](../../constraints/con/individual_authorship.md) unresolved.
        Students must choose observations and defend their reasoning [without AI assistance](../../constraints/con/ai_assistance.md).
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        Supplied syntax and competing repairs aim to keep work feasible without AI ([RISK:ai_dependency](../../risks/risk/ai_dependency.md)) and make students choose evidence ([RISK:command_following](../../risks/risk/command_following.md)) for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
        [A patch that reveals the answer](../../risks/risk/revealing_repairs.md) weakens that evidence.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        In the [exam pilot](../../assessment/exam.md), check whether students can select the correct patch by running the reported example alone.
        If so, redesign the candidates to require a distinguishing case.
        If students can still pass by matching code patterns without explaining behavior, reconsider how much of the repair to supply.
      "%,
    },
    {
      heading = "What to teach first",
      text = m%"
        To fit [tool instruction](../../constraints/con/tool_learning_time.md) into the course, teach each required operation before assessing it.
        Provide syntax references, tests and patches so implementation speed does not dominate diagnosis.
        For [consistent delivery](../../constraints/con/consistent_delivery.md), document expected behavior, starting states, resets, permitted help, observable evidence and grading examples.

        Start with a supplied Python function.
        For example, if Ana votes twice and Ben once, a function that counts every accepted vote event reports three voters.
        A patch that subtracts one appears to work.
        Ask the student for a counterexample and a prediction before running it.

        Move to a [familiar application](evaluate_lecture_polls.md) when the question requires evidence from more than one component.
        If students cannot [trace an ordinary action](../../constraints/con/system_complexity.md), simplify the application before using it to assess diagnosis.
      "%,
    },
    {
      heading = "Scope of lab work",
      text = m%"
        [CON:ai_assistance](../../constraints/con/ai_assistance.md) prohibits AI assistance in labs and exams.
        Staff supply testable scenarios, acceptance thresholds and working checks.
        Students [adapt the checks](../../delivery/independent-work.md#what-students-change), choose evidence and explain the result.
        This leaves less practice in eliciting requirements and writing scripts from scratch, neither of which is required.
        [Patch release timing](release_changes_together.md) is a separate exam decision.

        When reviewing a proposed lab, name the decision the student makes unaided and the evidence another [instructor](../../constraints/con/consistent_delivery.md) can check.
        Revisit the scope if students can complete the lab by following instructions alone or spend the investigation learning the tools.
      "%,
    },
  ],
} | (import "../decision.ncl")
