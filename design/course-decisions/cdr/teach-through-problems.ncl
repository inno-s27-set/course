{
  key = "teach-through-problems",
  title = "Teach concepts through tutorials and lab problems",
  status = "Current teaching approach",
  introduction = "Use the [scheduled lectures](../../constraints/con/course-workload.md) as tutorials that prepare students for the lab.",
  sections = [
    {
      heading = "From a decision to a problem",
      text = m%"
        Teach concepts, principles and tradeoffs by working through a decision.
        Ask students to predict what will happen and explain what they would check.
        Build each lab around problems that motivate [independently reproducible exercises](isolate-exercises.md).
        Give students the [wiki of course terms](../../../wiki/README.md) from day one so they can look up a term or procedure when they need it.

        A theory-only lecture can cover more terms.
        Working through a problem takes time but lets the instructor see which prediction students cannot yet explain before they need it in the lab.
        Plan this work within the existing lecture slot.
        The [optional tutorial after a lecture](../../curriculum/overview.md#delivery-constraints) has no separate time allocation.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Use the [weekly plans](../../plans/README.md) to trace a decision from demonstration to practice.
        If students need a concept before they encounter it or cannot find the relevant term during setup, adjust the tutorial or the [reference links](../../delivery/reference.md#commands-in-lab-guides) before adding material.
      "%,
    },
  ],
} | (import "../decision.ncl")
