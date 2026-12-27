let r = import "../../../registry.ncl" in
{
  coverage = import "./coverage.ncl",
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").revision,
  check-evidence = [
    {
      item = r.competencies.verify-deployment.id,
      role = "check",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "Week 2 boundary",
      timing = "week-end",
      locator = "check, limit",
      scope = "Compare staging with main and replay both links",
      support = m%"
        Show merged change and explain stale page.
        Workflow supplied.
      "%,
    },
    {
      item = r.competencies.communicate-evidence.id,
      role = "practise",
      evidence = "planned",
      performance = "explain",
      guidance = "guided",
      anchor = "Week 2 boundary",
      timing = "week-end",
      source = "design/assessment/assessment.md#L694-L700",
      scope = "Distinguish prediction, observation and interpretation",
      support = "Example asks for the actual destination and last successful deployment revision.",
    },
  ],
  quiz = "QUIZ-02",
  key = "revision",
  status = "draft",
  title = "The teacher still sees the wrong poll results after a merge",
  notes = "../delivery/collaboration",
  swp = "Individual contributions",
  requires = ["setup"],
  level = "Apply",
  check = "Show the merged change and verify both poll links on staging. Explain why the page was still wrong after the merge.",
  limit = "Read a supplied workflow. Defer advanced history repair and grading written reviews.",
  lecture = import "../../../../lectures/lecture-02/session.ncl",
  lab = import "../../../../labs/lab-02/lab/lab.ncl",
}
