let contracts = import "../contracts.ncl" in
{
  question | optional | contracts.text,
  problem | optional | contracts.problem,
  minutes | optional | std.number.PosNat,
  focus | optional | String,
  tasks | optional | Array (Array Dyn),
  slides | optional | Array { .. },
  activities
    | optional
    | Array {
      problem | optional | contracts.problem,
      operations | optional | Array contracts.operation,
      ..
    },
  ..
}
