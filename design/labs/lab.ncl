let contracts = import "../contracts.ncl" in
{
  entity-type | [| 'Lab |] | default = 'Lab,
  problem | optional | contracts.problem,
  intro | contracts.text,
  setup | optional | contracts.text,
  closing | optional | contracts.text,
  evidence | optional | { _ : contracts.text },
  minutes | std.number.PosNat,
  routine | Bool | default = true,
  exercises
    | std.contract.from_predicate (fun specs => std.record.fields specs != []),
}
