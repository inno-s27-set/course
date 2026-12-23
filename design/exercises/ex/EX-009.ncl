let r = import "../../registry.ncl" in
{
  title = "Compare two checks for an ignored change",
  description = m%"
    Proposed exercise. Predict and demonstrate which supplied checks detect an ignored switch. Explain a remaining blind spot.
  "%,
  teaching = {
    "%{r.operations.run_test}" = "practise",
    "%{r.concepts.test_oracle}" = "practise",
  },
  sections = [
    {
      heading = "Practise",
      text = m%"
        [Run the supplied tests](../../operations/op/OP-008.md) on both correct and faulty variants and compare their [oracles](../../concepts/concept/CONCEPT-007.md).
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        Reset two voters between runs. Run total and per-choice assertions separately on correct and ignored-switch implementations. Report expected and actual values for all four combinations and distinguish failure from skipped execution. Check [local test execution](../../delivery/full-pilot.md#test-execution).
        See the [pilot assessment](../../delivery/full-pilot.md) before scheduling.
      "%,
    },
    {
      heading = "Constraints",
      text = m%"
        Use the [investigation budget](../../constraints/con/CON-007.md) to limit the case to one poll.
      "%,
    },
  ],
}
