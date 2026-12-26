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
  draft | contracts.choice [ true ],
  instructor | optional | contracts.sections,
  capabilities | optional | contracts.capabilities,
  requires | optional | Array contracts.item-id | contracts.unique,
  activity-scope | optional | not_exported,
  activity-order | optional | not_exported,
  activity | optional | not_exported,
  activities | optional | Array contracts.activity | std.array.NonEmpty,
  student | { title | contracts.title, sections | contracts.sections },
}
