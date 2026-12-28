let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let session = import "../../../../lectures/lecture-07/session.ncl" in
let LAB = import "../../../../labs/lab-07/lab/lab.ncl" in
{
  inputs.assumed = {
    background = [claims.correlate-request, claims.locate-handler],
  },
  outcomes.expected = {
    knowledge = [
      { item = r.principles.latest-accepted-update, actions = ["apply"] },
      { item = r.principles.moving-preserves-total, actions = ["apply"] },
    ],
    competencies = [r.competencies.inspect-stored-state.indicators.compare-rows.levels.intermediate],
    scope = m%"
      Predict the tally for another poll, adapt the supplied filter and explain what the original check missed.
      Adapt supplied filters and interpret a supplied join.
      Keep the replay local.
      No patch deployment, debugger inspection or schema design is scheduled.
    "%,
  },
  quiz = "QUIZ-07",
  key = "count",
  status = "draft",
  requires = ["handler", "persistence"],
  context = "Exercises 1 and 2 verify the app and trace a vote. Exercise 3 models two faults without changing it. Exercise 4 compares functions on independent inputs. See the [pilot decisions and gaps](../../../curriculum/week-7.md).",
  lecture = session,
  lab = LAB & { instructor = (import "../../../labs/instructor/lab-07.ncl") session LAB },
}
