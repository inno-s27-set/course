let contracts = import "../contracts.ncl" in
{
  id | contracts.lab_exercise_id,
  minutes | std.number.PosNat,
  student | { title | contracts.title, sections | contracts.sections },
  requires | Array contracts.item_id | contracts.unique,
  outcomes | Array contracts.outcome | std.array.NonEmpty,
  activities | Array contracts.activity | std.array.NonEmpty,
  capabilities | contracts.capabilities,
  instructor | { evidence | Array contracts.text | std.array.NonEmpty, notes | optional | contracts.text },
}
