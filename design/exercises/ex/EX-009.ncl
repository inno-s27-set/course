{
  title = "Compare two checks for an ignored change",
  description = m%"
    Proposed exercise. Predict and demonstrate which supplied checks detect an ignored switch. Explain a remaining blind spot.
  "%,
  teaching = {
    OP-008 = "practise",
    CONCEPT-007 = "practise",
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
        [CAP-018](../../capabilities/cap/CAP-018.md) is required. Check [local test execution](../../software-variants/full-pilot.md#test-execution).
        See the [pilot assessment](../../software-variants/full-pilot.md) before scheduling.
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
