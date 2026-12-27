let r = import "../../../registry.ncl" in
{
  coverage = import "./coverage.ncl",
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").handler,
  check-evidence = [
    {
      item = r.tools.python-debugger.id,
      role = "check",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "Week 6 boundary",
      timing = "week-end",
      locator = "check",
      scope = "Pause a second request and show input and caller",
      support = m%"
        Live observation required.
        Passing tests cannot demonstrate debugger use.
      "%,
    },
    {
      item = { unresolved = "Trace the value that selects a branch" },
      role = "check",
      evidence = "planned",
      performance = "explain",
      guidance = "unknown",
      anchor = "Week 6 boundary",
      timing = "week-end",
      locator = "check",
      scope = "Identify the branch-selecting value",
      support = m%"
        Second request.
        No guarantee of independent probe choice.
      "%,
    },
  ],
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
