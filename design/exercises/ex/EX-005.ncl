{
  title = "Locate a wrong choice in the voting rule",
  description = m%"
    Proposed exercise. Predict the new choice and locate the first incorrect value for Ana. Apply the supplied rule repair only if the branch explains the defect, then repeat from the same seed.
  "%,
  sections = [
    {
      heading = "Assume",
      text = m%"
        Apply a supplied patch and verify its diff.
      "%,
    },
    {
      heading = "Practise",
      text = m%"
        Find the caller and inspect the arguments and return for one request.
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        Pause one repeatable request in caller and callee. Inspect the frame, arguments, selected branch and result. Reset the seed and repeat at the same stops after the supplied change. The [local debugger setup](../../delivery/full-pilot.md#local-debugging) also needs rehearsal.
        See the [pilot assessment](../../delivery/full-pilot.md) before scheduling.
      "%,
    },
    {
      heading = "Constraints",
      text = m%"
        Use one worker on a [student laptop](../../constraints/con/CON-010.md) and a separate local fixture to avoid blocking staging.
      "%,
    },
  ],
}
