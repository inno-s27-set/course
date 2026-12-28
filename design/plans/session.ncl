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
    | Array (std.contract.Sequence [
      {
        actor | optional | contracts.choice ["student", "staff"],
        problem | optional | contracts.problem,
        operations | optional | Array contracts.operation,
        ..
      },
      std.contract.from_predicate (fun step =>
        !(std.record.has_field "operations" step) || std.record.has_field "actor" step
      ),
      contracts.activity-actor,
    ]),
  ..
}
