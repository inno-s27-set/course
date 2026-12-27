# Check the record shapes used before Python resolves exercises and validates the schedule.
let contracts = import "../contracts.ncl" in
let Lab = import "../labs/lab.ncl" in
let Defense = {
  minutes | std.number.PosNat,
  focus | String,
  tasks | Array (Array Dyn),
}
in
let Session = import "session.ncl" in
let coverage-types = import "../curriculum/coverage-types.ncl" in
let Intent = contracts.learning-targets & { scope | optional | contracts.text } in
let Plan = {
  inputs | optional | { assumed | Intent & { background | optional | coverage-types.Assumptions } },
  outcomes | optional | { expected | Intent },
  coverage | optional | coverage-types.Judgments,
  question | optional | contracts.text,
  problem | optional | contracts.problem,
  quiz | optional | String,
  key | optional | contracts.key,
  title | String,
  readings | optional | Array String,
  reading-evidence
    | optional
    | Array {
      assignment | contracts.text,
      passage | contracts.text,
      completion | contracts.timing,
    },
  practice-evidence | optional | contracts.evidence,
  swp-evidence | optional | contracts.evidence,
  exam-evidence | optional | contracts.evidence,
  status | optional | String,
  requires | optional | Array String,
  lecture | optional | Session,
  lab | optional | std.contract.any_of [Lab, Defense],
  ..
}
in
std.contract.Sequence [
  Plan,
  std.contract.from_predicate (fun plan =>
    std.array.all
      (fun field => !(std.record.has_field field plan))
      ["check", "checks", "check-order", "check-by-id", "checkpoint", "check-evidence", "quiz-questions"]
  ),
]
