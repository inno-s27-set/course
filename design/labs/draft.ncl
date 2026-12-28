let contracts = import "../contracts.ncl" in
let Fields = {
  problem | optional | contracts.problem,
  # Standalone sources acquire these fields when scheduled.
  key | optional | contracts.lab-exercise-id,
  id | optional | contracts.lab-exercise-ref,
  checkpoint | optional | contracts.checkpoint,
  autochecker-eligible | optional | Bool,
  minutes | std.number.PosNat,
  draft | contracts.choice [ true ],
  instructor | optional | contracts.sections,
  capabilities | optional | contracts.capabilities,
  requires | optional | Array contracts.item-id | contracts.unique,
  activity-scope | not_exported | default = null,
  activities-order | optional | contracts.order activities,
  activities
    | optional
    | contracts.lab-activities activity-scope
    | { _ : contracts.lab-activity-fields }
    | { _ : contracts.activity-actor },
  student | { title | contracts.title, sections | contracts.sections },
}
in
std.contract.Sequence [Fields, contracts.paired-activities, contracts.student-section-order]
