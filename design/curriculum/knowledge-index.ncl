# Follow the weekly schedule, including unannotated uses with unknown actions.
let get = std.record.get_or in
let many = fun field => get field [] in
let each = std.array.flat_map in
let emit = fun context kind record refs =>
  std.array.map (fun ref =>
    let occurrence = context & {
      actions = get ref [] (get "knowledge" {} record),
      guidance = get "guidance" "unknown" record,
    } & (if std.record.has_field "changed-case" record then
      { changed-case = record.changed-case } else {})
    in
    { item = ref, field = kind, use = occurrence }
  ) (std.array.filter (std.string.is_match "^(CONCEPT|PRIN)@") refs)
in
let guidance-for = fun role =>
  if role == "guided" || role == "independent" then { guidance = role } else {}
in
let activity = fun week step =>
  let anchor = if std.string.is_match "^ACT@" step.id then step.id else "ACT@%{week}//%{step.id}" in
  let context = { plan = week, source = anchor } in
  let teaching = get "teaching" {} step in
  each (fun ref =>
    let role = teaching."%{ref}" in
    if role == "assume" then emit context "requires" {} [ref]
    else if role == "introduce" then emit context "introduces" {} [ref]
    else emit context "practises" (guidance-for role) [ref]
  ) (std.record.fields teaching)
  @ each (fun op =>
    let point = context & { operation = op.id, support = get "support" (get "support" "" step) op } in
    let guided = guidance-for op.role in
    emit point "requires" (op & guided) (many "requires" op)
    @ emit point "introduces" op (many "introduces" op)
    @ emit point "practises" (op & guided) (many "practises" op)
  ) (many "operations" step)
in
let scheduled = fun entry =>
  let week = entry.id in
  let lecture = get "lecture" {} entry.spec in
  let lab = get "lab" {} entry.spec in
  let exercises = std.record.values (get "exercises" {} lab) in
  let checks = each (fun ex => many "checks" (get "checkpoint" {} ex)) exercises
    @ many "checks" lab @ many "checks" entry.spec in
  emit { plan = week, source = "%{week}/lecture" } "introduces" {} (many "introduce" lecture)
  @ each (fun ex => emit { plan = week, source = ex.id } "requires" {} (many "requires" ex)) exercises
  @ each (activity week) (many "activities" lecture @ each (many "activities") exercises)
  @ each (fun check =>
    emit { plan = week, source = check.id, support = get "support" "" check }
      "checks" check (many "items" check)
  ) checks
in
fun decisions weeks =>
  let uses = each scheduled weeks in
  let ids = std.array.dedup (std.array.map (fun row => row.item) (decisions @ uses)) in
  let index = std.array.fold_left (fun acc key => acc & { "%{key}" = {} }) {} ids in
  {
    order = ids,
    by-id = std.record.map (fun key _ =>
      let matches = std.array.filter (fun row => row.item == key) uses in
      let group = fun name => std.array.map (fun row => row.use)
        (std.array.filter (fun row => row.field == name) matches) in
      let decision = std.array.fold_left (fun acc row =>
        if row.item == key then std.record.remove "item" row else acc
      ) {} decisions in
      decision & {
        requires = group "requires",
        introduces = group "introduces",
        practises = group "practises",
        checks = group "checks",
      }
    ) index,
  }
