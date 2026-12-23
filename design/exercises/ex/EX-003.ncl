let r = import "../../registry.ncl" in
{
  title = "Correlate a changed vote with a handler event",
  description = m%"
    Proposed exercise. Identify which of two events belongs to Ana’s change and show separately whether the change committed.
  "%,
  teaching = {
    "%{r.operations.execute_read_only_query}" = "assume",
    "%{r.operations.find_request_in_logs}" = "practise",
  },
  sections = [
    {
      heading = "Assume",
      text = m%"
        Use a supplied [read-only query](../../operations/op/OP-001.md) in a separate session.
      "%,
    },
    {
      heading = "Practise",
      text = m%"
        [Find the matching event](../../operations/op/OP-004.md) and justify the match when timestamps coincide.
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        Send two requests to the same path within one second. Match each distinct response ID to exactly one handler entry in the isolated stream. Independently read the latest choice by poll and voter before and after the switch. Distinguish absence from failed access.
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
