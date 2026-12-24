{
  quiz = "QUIZ-06",
  key = "handler",
  status = "draft",
  title = "A valid vote change gets the wrong status",
  notes = "../plans/backend",
  swp = "Maintenance and architecture",
  requires = ["access"],
  level = "Apply",
  check = "Pause a second request, show its input and caller and identify the value that selected the branch. A passing test leaves debugger use unobserved.",
  limit = "Navigate supplied code and make a small change. Defer designing a new architecture and writing ADRs.",
  lecture = import "../../../../lectures/lecture-06/session.ncl",
  lab = import "../../../../labs/lab-06/lab/lab.ncl",
}
