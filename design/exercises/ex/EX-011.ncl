let r = import "../../registry.ncl" in
{
  title = "Judge a results latency claim",
  description = m%"
    Proposed exercise. Compare the completed workload with the [proposed target](../../topics/quality.md#worked-example), classify all attempts and defend a verdict limited to that run.
  "%,
  teaching = {
    "%{r.operations.run_test}" = "practise",
    "%{r.concepts.measurement_boundary}" = "practise",
  },
  sections = [
    {
      heading = "Practise",
      text = m%"
        [Run a supplied test](../../operations/op/OP-008.md) and verify the [measurement boundary](../../concepts/concept/CONCEPT-008.md), build, seed, rate, duration and failures in its report.
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        Compare planned starts with unique attempts. Capture dispatch, completion or timeout, status and body validation. Include a late reply, wrong result and timeout. Flag missing starts or incomplete reports before computing the success fraction. Rehearse the [runner and VM](../../delivery/full-pilot.md#timed-results).
        See the [pilot assessment](../../delivery/full-pilot.md) before scheduling.
      "%,
    },
    {
      heading = "Constraints",
      text = m%"
        Use only an isolated [course VM](../../constraints/con/CON-011.md) on the [university network](../../constraints/con/CON-012.md).
        Until staff rehearse execution, use a supplied report for interpretation only. It cannot show that students ran the test.
      "%,
    },
  ],
}
