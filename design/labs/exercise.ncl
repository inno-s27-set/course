let contracts = import "../contracts.ncl" in
{
  problem | optional | contracts.problem,
  # Standalone sources acquire these fields when scheduled.
  key | optional | contracts.lab-exercise-id,
  id | optional | contracts.lab-exercise-ref,
  check-order | optional | not_exported,
  check-by-id | optional | not_exported,
  checks | optional | Array contracts.check,
  minutes | std.number.PosNat,
  student | { title | contracts.title, sections | contracts.sections },
  requires | Array contracts.item-id | contracts.unique,
  activity-scope | optional | not_exported,
  activity-order | optional | not_exported,
  activity | optional | not_exported,
  activities | Array contracts.activity | std.array.NonEmpty,
  capabilities | contracts.capabilities,
  instructor | { evidence | Array contracts.text | std.array.NonEmpty, notes | optional | contracts.text },
}
