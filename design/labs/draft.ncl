let contracts = import "../contracts.ncl" in
{
  id | contracts.lab_exercise_id,
  minutes | std.number.PosNat,
  draft | contracts.choice [true],
  instructor | optional | contracts.sections,
  capabilities | optional | contracts.capabilities,
  outcomes | optional | Array contracts.outcome | std.array.NonEmpty,
  requires | optional | Array contracts.item_id | contracts.unique,
  activities | optional | Array contracts.activity | std.array.NonEmpty,
  student | { title | contracts.title, sections | contracts.sections },
}
