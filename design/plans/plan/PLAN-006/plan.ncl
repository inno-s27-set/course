{
  quiz = "QUIZ-06",
  key = "handler",
  status = "draft",
  title = "A valid vote change gets the wrong status",
  notes = "../topics/backend",
  swp = "Maintenance and architecture",
  requires = ["access"],
  level = "Apply",
  check = "Pause a second request, show its input and caller and identify the value that selected the branch. A passing test leaves debugger use unobserved.",
  limit = "Navigate supplied code and make a small change. Defer designing a new architecture and writing ADRs.",
  lecture = {
    minutes = 90,
    focus = "Separating the FastAPI handler and service makes a rule easier to test in isolation but adds a call to trace. Compare an inline rule.",
  },
} & (import "../../../../labs/lab-06/lab/plan.ncl")
