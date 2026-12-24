# Check the record shapes used before Python resolves exercises and validates the schedule.
let contracts = import "../contracts.ncl" in
let Record = { .. } in
let Session = {
  minutes | optional | std.number.PosNat,
  focus | optional | String,
  tasks | optional | Array (Array Dyn),
  activities | optional | Array Record,
  ..
} in
{
  quiz | optional | String,
  key | optional | String,
  title | String,
  readings | optional | Array String,
  status | optional | String,
  requires | optional | Array String,
  lecture | optional | Session,
  lab_id | optional | String,
  lab | optional | Session,
  outcomes | optional | Array contracts.outcome | std.array.NonEmpty,
  checks | optional | Array Record,
  ..
}
