let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.local-startup],
  },
  outcomes.expected = {
    tools = [r.tools.git, r.tools.github],
    scope = "Identify the merged fix and show the approval and merge. Use the supplied staging command.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").revision,
  practice-evidence = [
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
  limit = "Read a supplied workflow. Defer advanced history repair and grading written reviews.",
  lecture = import "../../../../lectures/lecture-02/session.ncl",
  lab = import "../../../../labs/lab-02/lab/lab.ncl",
}
