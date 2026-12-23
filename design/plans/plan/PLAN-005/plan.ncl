{
  quiz = "QUIZ-05",
  key = "access",
  status = "draft",
  title = "A teacher cannot close their own poll",
  notes = "../topics/browser",
  swp = "Customer access",
  requires = ["staging"],
  level = "Analyze",
  check = "Use the API contract and a changed request to distinguish a missing session from an authenticated user lacking permission.",
  limit = "Inspect the browser and API with disposable accounts. Defer frontend development and implementing authentication.",
  lecture = {
    minutes = 90,
    focus = "Demonstrate a breakpoint, caller inspection and resume in the session lookup. Server sessions allow central revocation but require a lookup. Compare a self-contained signed token before expiry.",
  },
} & (import "../../../../labs/lab-05/lab/plan.ncl")
