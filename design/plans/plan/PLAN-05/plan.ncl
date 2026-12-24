{
  quiz = "QUIZ-05",
  key = "access",
  status = "draft",
  title = "A teacher cannot close their own poll",
  notes = "../plans/browser",
  swp = "Customer access",
  requires = ["staging"],
  level = "Analyze",
  check = "Use the API contract and a changed request to distinguish a missing session from an authenticated user lacking permission.",
  limit = "Inspect the browser and API with disposable accounts. Defer frontend development and implementing authentication.",
  lecture = import "../../../../lectures/lecture-05/session.ncl",
  lab = import "../../../../labs/lab-05/lab/lab.ncl",
}
