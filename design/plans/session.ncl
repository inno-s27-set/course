let contracts = import "../contracts.ncl" in
{
  problem | optional | contracts.problem,
  minutes | optional | std.number.PosNat,
  focus | optional | String,
  tasks | optional | Array (Array Dyn),
  slides | optional | Array { teaching-evidence | optional | contracts.teaching-evidence, .. },
  activities
    | optional
    | Array {
      problem | optional | contracts.problem,
      teaching-evidence | optional | contracts.teaching-evidence,
      operations | optional | Array { teaching-evidence | optional | contracts.teaching-evidence, .. },
      ..
    },
  ..
}
