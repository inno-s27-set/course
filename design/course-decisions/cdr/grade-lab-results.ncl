{
  key = "grade-lab-results",
  title = "Allow repeated checks of the submitted lab result",
  status = "Peer and CI credit unresolved",
  introduction = "For labs 1–9, allow [unlimited automated checks](../../assessment/assessment.md#automated-lab-checks) before the deadline and keep the highest score from one completed attempt.",
  sections = [
    {
      heading = "What a successful check establishes",
      text = m%"
        A single attempt limits checker load but makes an early mistake costly.
        Retries let students use feedback to repair and verify the same work.
        Keep the technical result and report from the same attempt so the recorded score describes one submission.

        For staging labs, compare the course requirements, the [submitted revision](../../assessment/assessment.md#matching-a-deployment-to-a-submission) and its running behavior and configuration.
        An endpoint can work after a temporary fix that the submitted configuration would lose.
        A VM check cannot establish how a student used a local tool or reasoned about the fault.
        Use [observed demonstrations](../../assessment/assessment.md#formative-practical-checks) and the [live defense](live-defense.md) for individual evidence.
      "%,
    },
    {
      heading = "Peer review and CI",
      text = m%"
        The [handoff](https://github.com/inno-s27-set/course/blob/41a55d0001a4e49c21830c2183d8ea3127700e36/design/handoff.md#checker-retries-and-evidence) says peer review participation affects the grade and continuous integration (CI) activity does not.
        Two points need resolution before applying that rule.

        - The [current lab score](../../assessment/assessment.md#evidence-for-each-component) allocates 90% to technical results and 10% to report completeness.
          It assigns no points to [review participation](review-in-pairs.md), and the [passing criteria](../../assessment/assessment.md#passing-criteria) specify no separate review minimum.
          Decide how missing participation changes the result.
        - In Lab 1, [Q58](../../handoff.md#q58--week-1-technical-credit) and the [automated checks](../../assessment/assessment.md#automated-lab-checks) require a successful GitHub workflow for full technical credit.
          Decide whether that exception remains when local readiness passes but the workflow fails.
      "%,
    },
  ],
} | (import "../decision.ncl")
