# Check the record shapes used before Python resolves exercises and validates the schedule.
let contracts = import "../contracts.ncl" in
let Lab = import "../labs/lab.ncl" in
let Defense = {
  minutes | std.number.PosNat,
  focus | String,
  tasks | Array (Array Dyn),
} in
let Record = { .. } in
let Session = import "session.ncl" in
{
  question | optional | contracts.text,
  problem | optional | contracts.problem,
  quiz | optional | String,
  key | optional | String,
  title | String,
  readings | optional | Array String,
  status | optional | String,
  requires | optional | Array String,
  lecture | optional | Session,
  # Public checks supply an empty record when the private checkout is absent.
  lab | optional | std.contract.any_of [{}, Lab, Defense],
  outcomes | optional | Array contracts.outcome | std.array.NonEmpty,
  checks | optional | Array Record,
  ..
}
