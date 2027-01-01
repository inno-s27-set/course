{
  key = "evaluate-supplied-repairs",
  title = "Prioritize diagnosis and evaluation of supplied repairs",
  status = "Current exam direction",
  introduction = "Current direction for SET.",
  sections = [
    {
      heading = "Decision",
      text = m%"
        Prioritize independent investigation and comparison of supplied patches in the exam.
        The [target competencies](../../competencies/README.md) define the expected performance for [reproduction](../../competencies/cmp/reproduce-discrepancy.md), [tracing](../../competencies/cmp/trace-behavior.md), [diagnosis](../../competencies/cmp/diagnose-discrepancy.md) and [repair evaluation](../../competencies/cmp/evaluate-repairs.md).

        The proposed exam also asks students to [judge compliance](../../competencies/cmp/judge-compliance.md) and [evaluate the checks themselves](../../competencies/cmp/evaluate-check.md).
        A weak check can pass on a correct system.
        Students need to explain when to improve the check, leave the implementation alone or reject every proposed repair.
      "%,
    },
    {
      heading = "Why supply competing repairs?",
      text = m%"
        Students will take [different roles in SWP](../../constraints/con/swp-roles.md) but share a [common preparation in SET](prepare-for-swp.md).
        A teammate who reviews a change needs to judge its effects even when someone else wrote it.
        Use [past SWP tasks](../../curriculum/swp-evidence.md) to choose realistic examples of this shared responsibility.

        Writing a repair from scratch would also exercise implementation.
        Within the [available time](../../constraints/con/investigation-time.md), slower implementers might have little opportunity to compare explanations or test alternatives.
        Supplying competing patches gives every student a chance to expose a plausible mistake, even when several patches pass the reported example.
        The exam therefore provides limited evidence of a student's ability to write a repair from scratch.

        A passing check alone leaves [individual authorship](../../constraints/con/individual-authorship.md) unresolved.
        Students must choose observations and defend their reasoning [without AI assistance](../../constraints/con/ai-assistance.md).
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        Supplied syntax and competing repairs aim to keep work feasible without AI ([RISK:ai-dependency](../../risks/risk/ai-dependency.md)) and make students choose evidence ([RISK:command-following](../../risks/risk/command-following.md)) for [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).
        [A patch that reveals the answer](../../risks/risk/revealing-repairs.md) weakens that evidence.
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
        To fit [tool instruction](../../constraints/con/tool-learning-time.md) into the course, teach each required operation before assessing it.
        Provide syntax references, tests and patches so implementation speed does not dominate diagnosis.
        For [consistent delivery](../../constraints/con/consistent-delivery.md), document expected behavior, starting states, resets, permitted help, observable evidence and grading examples.

        Start with a supplied Python function.

        > **Example — Lecture Polls.**
        > If Ana votes twice and Ben once, a function that counts every accepted vote event reports three voters.
        > A patch that subtracts one appears to work.
        > Ask the student for a counterexample and a prediction before running it.

        Move to a [familiar application](evaluate-lecture-polls.md) when the question requires evidence from more than one component.
        If students cannot [trace an ordinary action](../../constraints/con/system-complexity.md), simplify the application before using it to assess diagnosis.
      "%,
    },
    {
      heading = "Scope of lab work",
      text = m%"
        [CON:ai-assistance](../../constraints/con/ai-assistance.md) prohibits AI assistance in labs and exams.
        SET provides no free coding agent for the cohort.
        Make [every required task feasible without one](../../constraints/con/feasibility-without-ai.md).

        Staff supply testable scenarios, acceptance thresholds, instrumentation, configuration and working tests.
        No required task asks students to execute a peer’s submission.
        Students [adapt the checks](../../delivery/independent-work.md#what-students-change), choose evidence and explain the result.
        This leaves less practice in eliciting requirements and writing scripts from scratch, neither of which is required.
        [Patch release timing](release-changes-together.md) is a separate exam decision.

        Treat [course documentation](../../curriculum/overview.md#sandbox-and-sources-of-truth) as authoritative.
        Explicitly flag any artifact students should question, including a test or a patch.
        Show the [requirements lifecycle](../../delivery/evaluate-evidence.md#instructor-example--a-requirement-changes) in lab repositories so students can trace a rule from one release to the next and identify the applicable test.
        Staff maintain requirements and architecture documentation.
        Students use those records to judge behavior without having to update them.

        When reviewing a proposed lab, name the decision the student makes unaided and the evidence another [instructor](../../constraints/con/consistent-delivery.md) can check.
        Revisit the scope if students can complete the lab by following instructions alone or spend the investigation learning the tools.
      "%,
    },
  ],
} | (import "../decision.ncl")
