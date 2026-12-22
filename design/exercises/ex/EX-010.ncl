{
  title = "Locate the first wrong result on a request path",
  description = m%"
    Proposed exercise. Follow the [supplied diagram](../../topics/architecture.md#worked-example) in both directions. Identify two adjacent observations that bracket the first wrong value.
  "%,
  teaching = {
    OP-006 = "practise",
    OP-007 = "practise",
    OP-003 = "practise",
  },
  sections = [
    {
      heading = "Practise",
      text = m%"
        [Check the page](../../operations/op/OP-006.md), [locate the call](../../operations/op/OP-007.md) and [inspect values](../../operations/op/OP-003.md) across the return path.
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        Trace one isolated owner request for a closed poll through returned rows, computed counts, encoded body and settled page. Inspect caller, arguments, branch and result. Restore the seed and repeat at the same stops with only a response mapping defect. The body changes while computed counts stay fixed. Rehearse [the complete trace](../../software-variants/full-pilot.md#results-trace).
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
