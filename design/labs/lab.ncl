let shared = import "../exercises/shared.ncl" in
let Allocation = {
  exercise | std.string.Matches "^EX-[0-9]{2}$",
  minutes | std.number.PosNat,
} in
let Entry = std.contract.custom (fun label value =>
  std.contract.check (if std.record.has_field "exercise" value then Allocation else shared.activity) label value) in
{
  id | std.string.Matches "^LAB-[0-9]{2}$",
  environment | shared.text,
  stack | Array (std.string.Matches "^TOOL-[0-9]{3}$") | shared.unique,
  minutes | std.number.PosNat,
  routine_minutes | std.number.Nat | default = 0,
  outcomes | Array shared.outcome | default = [],
  investigations | Array {
    id | std.string.Matches "^[a-zA-Z0-9_-]+$",
    title | shared.title,
    minutes | std.number.PosNat,
    schedule | Array Entry | std.array.NonEmpty,
  } | std.array.NonEmpty,
}
