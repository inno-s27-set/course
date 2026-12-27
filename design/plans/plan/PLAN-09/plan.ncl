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
    scope = "Separate duplicate events from failed requests and judge the load report against the requirement.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").telemetry,
  quiz = "QUIZ-09",
  key = "telemetry",
  status = "draft",
  title = "Poll results time out on staging",
  swp = "Customer trial support",
  requires = ["staging", "handler", "quality"],
  level = "Evaluate",
  limit = "Use staff instrumentation and seeded activity. Defer alert configuration, tracing setup and load generation.",
  lecture = import "../../../../lectures/lecture-09/session.ncl",
  lab = import "../../../../labs/lab-09/lab/lab.ncl",
}
