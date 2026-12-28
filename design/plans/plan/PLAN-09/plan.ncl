let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.trace-timeout, claims.stale-revision, claims.stopped-service],
  },
  outcomes.expected = {
    knowledge = [
      { item = r.concepts.measurement-boundary, actions = ["apply"] },
    ],
    tools = [r.tools.openobserve],
    competencies = [r.competencies.reconcile-metric.indicators.group-records.levels.basic],
    scope = m%"
      Separate duplicate events from failed requests and judge the load report against the requirement.
      Use staff instrumentation and seeded activity.
      Defer alert configuration, tracing setup and load generation.
    "%,
  },
  quiz = "QUIZ-09",
  key = "telemetry",
  status = "draft",
  requires = ["staging", "handler", "quality"],
  lecture = import "../../../../lectures/lecture-09/session.ncl",
  lab = import "../../../../labs/lab-09/lab/lab.ncl",
}
