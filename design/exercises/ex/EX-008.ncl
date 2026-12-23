let r = import "../../registry.ncl" in
{
  title = "Verify who can close a poll",
  description = m%"
    Proposed exercise. Compare two authenticated teachers on the same open poll and demonstrate what a voter can do after each attempt.
  "%,
  teaching = {
    "%{r.concepts.authorization}" = "practise",
    "%{r.operations.send_http_request}" = "practise",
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
        Verify two teachers’ identities and poll ownership. After the non-owner’s denied close, accept a separate voter’s change. After the owner closes, reject another change. Read back poll state and the voter’s latest choice after each step, distinguishing absence from failed access. Verify [session isolation](../../delivery/full-pilot.md#account-separation).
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
