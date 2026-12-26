let contracts = import "../contracts.ncl" in
let Spec = import "spec.ncl" in
{
  problem | optional | contracts.problem,
  id | contracts.lab-id,
  environment | contracts.text,
  stack | Array contracts.tool-id | contracts.unique,
  software-requirements | optional | contracts.strings,
  checks | optional | Array contracts.check,
  minutes | std.number.PosNat,
  routine-minutes | std.number.Nat | default = 0,
  exercises
    | { _ : Spec }
    | std.contract.from_predicate (fun specs => std.record.fields specs != []),
}
