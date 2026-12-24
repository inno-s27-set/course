{
  quiz = "QUIZ-10",
  key = "workshop",
  status = "draft",
  title = "Investigate a fault and justify a repair",
  notes = "../assessment/exam",
  swp = "Reproducible bug reports",
  requires = ["handler", "count", "quality"],
  level = "Evaluate",
  check = "Match observations across a boundary and explain the fault. Test two patches separately from the same starting state on an input that distinguishes them. Verify the chosen repair on the original and comparison cases.",
  limit = "Work individually under supervision with working source, fault changes, both repairs, supplied references and conventional tools. No AI assistance, peer help or sharing exam work.",
  lecture = import "../../../../lectures/lecture-10/session.ncl",
  lab = import "../../../../labs/lab-10/lab/lab.ncl",
}
