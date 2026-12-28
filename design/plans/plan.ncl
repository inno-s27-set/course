# Check the record shapes used before Python resolves exercises and validates the schedule.
let contracts = import "../contracts.ncl" in
let Lab = import "../labs/lab.ncl" in
let Defense = {
  minutes | std.number.PosNat,
  focus | String,
  instructor | optional | { reference | contracts.text },
  tasks | Array (Array Dyn),
}
in
let Session = import "session.ncl" in
let coverage-types = import "../curriculum/coverage-types.ncl" in
let Intent = contracts.learning-targets & { scope | optional | contracts.text } in
let Plan = {
  inputs
    | optional
    | {
      assumed
        | Intent
        & { background | optional | coverage-types.Assumptions }
    },
  outcomes | optional | { expected | Intent },
  problem | optional | contracts.problem,
  quiz | optional | String,
  key | optional | contracts.key,
  readings | optional | Array String,
  reading-evidence
    | optional
    | Array {
      assignment | contracts.text,
      passage | contracts.text,
      completion | contracts.timing,
    },
  practice-evidence | optional | contracts.evidence,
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
      [
        "title",
        "notes",
        "swp",
        "level",
        "limit",
        "question",
        "materials",
        "background",
        "instructions",
        "help",
        "support-notes",
        "assessment-notes",
        "staff-tools",
        "swp-evidence",
        "check",
        "checks",
        "checks-order",
        "check-order",
        "check-by-id",
        "checkpoint",
        "check-evidence",
        "quiz-questions"
      ]
  ),
]
