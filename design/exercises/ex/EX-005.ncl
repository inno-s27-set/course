{
  title = "Locate a wrong choice in the voting rule",
  description = m%"
    Proposed exercise. Predict the new choice and locate the first incorrect value for Ana. Apply the supplied rule repair only if the branch explains the defect, then repeat from the same seed.
  "%,
  teaching = {
    OP-010 = "assume",
    OP-007 = "practise",
    OP-003 = "practise",
  },
  sections = [
    {
      heading = "Assume",
      text = m%"
        [Apply a supplied patch](../../operations/op/OP-010.md) and verify its diff.
      "%,
    },
    {
      heading = "Practise",
      text = m%"
        [Find the caller](../../operations/op/OP-007.md) and [inspect the arguments and return](../../operations/op/OP-003.md) for one request.
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        Pause one repeatable request in caller and callee. Inspect the frame, arguments, selected branch and result. Reset the seed and repeat at the same stops after the supplied change. The [local debugger setup](../../software-variants/full-pilot.md#local-debugging) also needs rehearsal.
        See the [pilot assessment](../../software-variants/full-pilot.md) before scheduling.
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
