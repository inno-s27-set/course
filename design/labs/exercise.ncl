let contracts = import "../contracts.ncl" in
{
  problem | optional | contracts.problem,
  id | contracts.lab_exercise_id,
  checks | optional | Array contracts.check,
  minutes | std.number.PosNat,
  student | { title | contracts.title, sections | contracts.sections },
  requires | Array contracts.item_id | contracts.unique,
  activities | Array contracts.activity | std.array.NonEmpty,
  capabilities | contracts.capabilities,
  instructor | { evidence | Array contracts.text | std.array.NonEmpty, notes | optional | contracts.text },
}
