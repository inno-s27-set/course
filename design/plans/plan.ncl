# Check the record shapes used before Python resolves exercises and validates the schedule.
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
  status | optional | String,
  requires | optional | Array String,
  lecture | optional | Session,
  lab | optional | Session,
  activities | optional | Array Record,
  outcomes | optional | Array Record,
  checks | optional | Array Record,
  ..
}
