let contracts = import "../contracts.ncl" in
let Fields =
  contracts.lecture-links
  & {
    question | optional | contracts.text,
    problem | optional | contracts.problem,
    minutes | optional | std.number.PosNat,
    focus | optional | String,
    tasks | optional | Array (Array Dyn),
    activities-order | optional | contracts.order activities,
    activities | optional | { _ : contracts.lecture-activity } | { _ : contracts.activity-actor },
    ..
  }
in
std.contract.Sequence [Fields, contracts.paired-activities]
