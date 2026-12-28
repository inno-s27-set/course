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
  problem | optional | contracts.problem,
  id | contracts.lab-id,
  instructor
    | optional
    | {
      reference | optional | contracts.text,
      materials | optional | contracts.text,
      help | optional | contracts.text,
      instructions | optional | contracts.text,
      delivery | optional | contracts.text,
      assessment | optional | contracts.text,
      staff-tools | optional | { _ : Array contracts.tool-id },
    },
  environment | contracts.text,
  stack | Array contracts.tool-id | contracts.unique,
  software-requirements | optional | contracts.strings,
  minutes | std.number.PosNat,
  routine-minutes | std.number.Nat | default = 0,
  exercises
    | std.contract.custom (fun label sources =>
      std.contract.check { _ : Spec } label (schedule id sources)
    )
    | std.contract.from_predicate (fun specs => std.record.fields specs != []),
}
