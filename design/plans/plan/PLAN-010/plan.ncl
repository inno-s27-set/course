{
  key = "workshop",
  status = "draft",
  title = "Investigate a fault and justify a repair",
  notes = "../assessment/exam",
  swp = "Reproducible bug reports",
  requires = ["handler", "count", "quality"],
  level = "Evaluate",
  check = "Match observations across a boundary and explain the fault. Test two patches separately from the same starting state on an input that distinguishes them. Verify the chosen repair on the original and comparison cases.",
  limit = "Work individually under supervision with working source, fault changes, both repairs, supplied references and conventional tools. No AI assistance, peer help or sharing exam work.",
  lecture = {
    minutes = 90,
    focus = "Revisit one incident and compare two earlier choices under changed constraints. Explain which benefit is lost and which cost remains.",
  },
  software_requirements = [
    "Supply working source, fault changes, both candidate repairs and a comparison input. Support matching observations across a boundary for the same request.",
    "Restore the same faulty revision and seed in separate copies for each candidate. Students justify a distinguishing input and verify the chosen repair on the failure and comparison cases. Preserve their edits and evidence.",
  ],
  lab = {
    minutes = 180,
    tasks = [
      [15, "Take the final quiz with four questions on week 9 and one on weeks 1–8"],
      [165, "Reproduce the failure and comparison, test competing causes, compare candidate patches and submit the report and applied repair before leaving"],
    ],
  },
}
