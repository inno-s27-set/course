let contracts = import "../contracts.ncl" in
let Spec = import "spec.ncl" in
let schedule = fun lab =>
  std.record.map (fun name source =>
    let scope = "%{lab}//%{name}" in
    let owner = source & { key = name, id = "EX@%{scope}" } in
    let spec =
      if std.record.has_field "checkpoint" source then
        owner & { checkpoint.scope = scope }
      else
        owner
    in
    if std.record.has_field "activity" spec then
      spec & { activity-scope = scope }
    else if std.record.has_field "activities" spec then
      std.record.update "activities" (contracts.scoped-activities scope spec.activities) spec
    else
      spec
  )
in
{
  teaching-evidence | optional | contracts.teaching-evidence,
  problem | optional | contracts.problem,
  id | contracts.lab-id,
  environment | contracts.text,
  stack | Array contracts.tool-id | contracts.unique,
  software-requirements | optional | contracts.strings,
  check-order | optional | not_exported,
  check-by-id | optional | not_exported,
  checks | optional | Array contracts.check,
  minutes | std.number.PosNat,
  routine-minutes | std.number.Nat | default = 0,
  exercises
    | std.contract.custom (fun label sources =>
      std.contract.check { _ : Spec } label (schedule id sources)
    )
    | std.contract.from_predicate (fun specs => std.record.fields specs != []),
}
