let contracts = import "../contracts.ncl" in
let Fields = {
  problem | optional | contracts.problem,
  # Standalone sources acquire these fields when scheduled.
  key | optional | contracts.lab-exercise-id,
  id | optional | contracts.lab-exercise-ref,
  checkpoint | contracts.checkpoint,
  autochecker-eligible | optional | Bool,
  minutes | std.number.PosNat,
  student | { title | contracts.title, sections | contracts.sections },
  requires | Array contracts.item-id | contracts.unique,
  activity-scope | not_exported | default = null,
  activities-order | contracts.order activities,
  activities
    | contracts.lab-activities activity-scope
    | { _ : contracts.lab-activity-fields }
    | { _ : contracts.activity-actor },
  capabilities | contracts.capabilities,
  instructor | { evidence | Array contracts.text | std.array.NonEmpty, notes | optional | contracts.text },
}
in
std.contract.Sequence [Fields, contracts.student-section-order]
