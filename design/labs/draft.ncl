let contracts = import "../contracts.ncl" in
{
  problem | optional | contracts.problem,
  # `key` is the local EX-NN; `id` is that key or the full EX@ identity.
  key | optional | contracts.lab_exercise_id,
  id | contracts.lab_exercise_ref,
  checks | optional | Array contracts.check,
  minutes | std.number.PosNat,
  draft | contracts.choice [ true ],
  instructor | optional | contracts.sections,
  capabilities | optional | contracts.capabilities,
  requires | optional | Array contracts.item_id | contracts.unique,
  activities | optional | Array contracts.activity | std.array.NonEmpty,
  student | { title | contracts.title, sections | contracts.sections },
}
