let contracts = import "../contracts.ncl" in
{
  problem | optional | contracts.problem,
  minutes | optional | std.number.PosNat,
  focus | optional | String,
  tasks | optional | Array (Array Dyn),
  activities | optional | Array { problem | optional | contracts.problem, .. },
  ..
}
