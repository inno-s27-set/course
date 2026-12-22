{
  title = "Verify who can close a poll",
  description = m%"
    Proposed exercise. Compare two authenticated teachers on the same open poll and demonstrate what a voter can do after each attempt.
  "%,
  teaching = {
    CONCEPT-006 = "practise",
    OP-012 = "practise",
  },
  sections = [
    {
      heading = "Practise",
      text = m%"
        Use [authorization](../../concepts/concept/CONCEPT-006.md) to predict each result. [Send the supplied requests](../../operations/op/OP-012.md) and show state before and after each action.
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        [CAP-017](../../capabilities/cap/CAP-017.md) is required. Use [CAP-001](../../capabilities/cap/CAP-001.md) for vote readback and verify [session isolation](../../software-variants/full-pilot.md#account-separation).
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
