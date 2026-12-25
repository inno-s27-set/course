let contracts = import "../contracts.ncl" in
let Spec = import "spec.ncl" in
{
  problem | optional | contracts.problem,
  id | contracts.lab_id,
  environment | contracts.text,
  stack | Array contracts.tool_id | contracts.unique,
  software_requirements | optional | contracts.strings,
  checks | optional | Array contracts.check,
  minutes | std.number.PosNat,
  routine_minutes | std.number.Nat | default = 0,
  exercises
    | { _ : Spec }
    | std.contract.from_predicate (fun specs => std.record.fields specs != []),
}
