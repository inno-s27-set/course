{
  title = "Correlate a changed vote with a handler event",
  description = m%"
    Proposed exercise. Identify which of two events belongs to Ana’s change and show separately whether the change committed.
  "%,
  teaching = {
    OP-001 = "assume",
    OP-004 = "practise",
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
        [CAP-011](../../capabilities/cap/CAP-011.md) is required. Also require [CAP-009](../../capabilities/cap/CAP-009.md) for event retrieval and [CAP-001](../../capabilities/cap/CAP-001.md) for the stored choice.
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
