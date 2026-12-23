let r = import "../../registry.ncl" in
{
  title = "Compare the vote exchange with the results page",
  description = m%"
    Unscheduled. [EX-006/page](EX-006.md) now covers this comparison in Lab 07.
    The original proposal follows. Record Ana’s change while voting is open and compare the fresh results response with the page after closure. Identify the first observed discrepancy.
  "%,
  teaching = {
    "%{r.operations.check_page}" = "practise",
  },
  sections = [
    {
      heading = "Practise",
      text = m%"
        [Check the page](../../operations/op/OP-006.md) and match each exchange to its session, action and poll.
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        Supply separate seeded voter and owner sessions and the response contract. Capture the change acknowledgement, close as owner and reload as voter. Match the fresh tally payload and settled page to the same poll.
        Check the [pilot assessment](../../delivery/full-pilot.md) and rehearse on the [student setup](../../delivery/full-pilot.md#browser-investigation) before scheduling.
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
