let contracts = import "../contracts.ncl" in
let Allocation = {
  exercise | contracts.lab_exercise_id,
  minutes | std.number.PosNat,
} in
let Entry = std.contract.custom (fun label value =>
  std.contract.check (if std.record.has_field "exercise" value then Allocation else contracts.activity) label value) in
{
  id | contracts.lab_id,
  environment | contracts.text,
  stack | Array contracts.tool_id | contracts.unique,
  minutes | std.number.PosNat,
  routine_minutes | std.number.Nat | default = 0,
  outcomes | Array contracts.outcome | default = [],
  investigations | Array {
    id | contracts.local_id,
    title | contracts.title,
    minutes | std.number.PosNat,
    schedule | Array Entry | std.array.NonEmpty,
  } | std.array.NonEmpty,
}
