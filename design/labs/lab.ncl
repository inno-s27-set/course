let contracts = import "../contracts.ncl" in
{
  problem | optional | contracts.problem,
  intro | contracts.text,
  setup | optional | contracts.text,
  closing | optional | contracts.text,
  evidence | optional | { _ : contracts.text },
  environment | contracts.text,
  stack | Array contracts.tool-id | contracts.unique,
  software-requirements | optional | contracts.strings,
  minutes | std.number.PosNat,
  routine-minutes | std.number.Nat | default = 0,
  exercises
    | std.contract.from_predicate (fun specs => std.record.fields specs != []),
}
