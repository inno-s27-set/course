{
  key = "grade-lab-results",
  title = "Score technical results and report completeness in practice labs",
  status = "Peer and CI credit unresolved",
  introduction = m%"
    For [labs 1–9](../../assessment/assessment.md#lab-weights), the [current lab score](../../assessment/assessment.md#evidence-for-each-component) allocates 90% to technical results and 10% to report completeness.
    The [retry policy](allow-checker-retries.md) determines which attempt counts.
  "%,
  sections = [
    {
      heading = "Why score the result?",
      text = m%"
        Students can use hints while they practise.
        Scoring how independently they reached a result could discourage them from asking for help and would require staff to observe every attempt.
        The checker can verify [deployed work](verify-deployed-work.md) against published requirements.
        It cannot establish how a student used a local tool or reasoned about the fault.
        Use [formative demonstrations](require-checkpoint-defenses.md) for feedback and the [live defense](live-defense.md) for evidence of independent reasoning.
      "%,
    },
    {
      heading = "Peer review and CI",
      text = m%"
        The [handoff](https://github.com/inno-s27-set/course/blob/41a55d0001a4e49c21830c2183d8ea3127700e36/design/handoff.md#checker-retries-and-evidence) says peer review participation affects the grade and continuous integration (CI) activity does not.
        Two questions remain open.

        - The current score assigns no points to [review participation](review-in-pairs.md), and the [passing criteria](../../assessment/assessment.md#passing-criteria) specify no separate review minimum.
          How should missing participation affect the result?
        - In lab 1, [Q58](../../handoff.md#q58--week-1-technical-credit) and the [automated checks](../../assessment/assessment.md#automated-lab-checks) require a successful GitHub workflow for full technical credit.
          Should that exception remain when local readiness passes but the workflow fails?
      "%,
    },
  ],
} | (import "../decision.ncl")
