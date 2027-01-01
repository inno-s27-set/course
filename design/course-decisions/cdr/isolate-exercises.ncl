{
  key = "isolate-exercises",
  title = "Let students start each exercise independently",
  status = "Current lab design",
  introduction = m%"
    Give every [exercise](../../labs/README.md#exercise-layout) a reproducible starting state.
    Keep a short chain of failures inside one exercise when one repair reveals the next symptom.
  "%,
  sections = [
    {
      heading = "Where to break a chain",
      text = m%"
        A continuous investigation lets students see the consequences of their repairs.
        If it spans exercises, a missed repair can block practice on a different skill.
        Mix independent failures with short chains and provide a reset or snapshot when another exercise needs an intermediate state.
        Staff must maintain those starting states as the software changes.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        During [lab rehearsal](../../delivery/rehearsal.md#investigation-structure), start each exercise without doing its predecessors.
        If a symptom depends on a change from an earlier exercise, fix the reset or keep the steps in one exercise.
        If a chain crowds out verification, [review the workload](fit-practice-in-class.md).
      "%,
    },
  ],
} | (import "../decision.ncl")
