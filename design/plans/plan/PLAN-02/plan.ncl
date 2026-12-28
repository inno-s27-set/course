let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.local-startup],
    tools = [r.tools.terminal-and-shell, r.tools.python-interpreter],
    knowledge = [{ item = r.principles.latest-accepted-update, actions = ["apply"] }],
    scope = "Reuse the Week 1 shell, Python invocation and latest-choice prediction with supplied commands. Give individual startup help where needed.",
  },
  outcomes.expected = {
    knowledge = [{ item = r.concepts.revision-identity, actions = ["apply"] }, { item = r.concepts.protected-merge, actions = ["apply"] }, { item = r.concepts.ci-outcome, actions = ["apply"] }],
    tools = [r.tools.git, r.tools.github, r.tools.github-actions, r.tools.browser],
    competencies = [r.competencies.prepare-change.indicators.review-diff.levels.basic, r.competencies.prepare-change.indicators.trace-approval.levels.basic, r.competencies.interpret-ci-run.indicators.match-run.levels.basic, r.competencies.verify-deployment.indicators.match-build.levels.basic, r.competencies.verify-deployment.indicators.replay-endpoint.levels.basic, r.competencies.verify-deployment.indicators.report-findings.levels.basic, r.competencies.trace-behavior.indicators.compare-trace.levels.basic],
    scope = m%"
      Use the supplied correction and commands to match approval, branch and main checks and both external responses to their revisions before and after deployment.
      Read a supplied workflow.
      Defer advanced history repair and grading written reviews.
    "%,
  },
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
  requires = ["setup"],
  lecture = import "../../../../lectures/lecture-02/session.ncl",
  lab = (import "../../../../labs/lab-02/lab/lab.ncl") & { instructor = import "../../../labs/instructor/lab-02.ncl" },
}
