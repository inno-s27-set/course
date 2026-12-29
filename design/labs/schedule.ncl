let contracts = import "../contracts.ncl" in
let Spec = import "spec.ncl" in
let schedule = fun lab =>
  std.record.map (fun name source =>
    let scope = "%{lab}//%{name}" in
    let owner = source & { key = name, id = "EX@%{scope}" } in
    let spec =
      if std.record.has_field "checkpoint" source then
        owner & { checkpoint.scope = scope }
      else
        owner
    in
    if std.record.has_field "activities" spec then
      spec & { activity-scope = scope }
    else
      spec
  )
in
fun identity raw =>
  let source = raw | (import "lab.ncl") in
  let lab = identity | contracts.lab-id in
  let exercises = schedule lab source.exercises | { _ : Spec } in
  std.record.update "exercises" exercises source & { id = lab }
