# Follow the weekly schedule, including unannotated uses with unknown actions.
let get = std.record.get_or in
let contracts = import "../contracts.ncl" in
let ordered = contracts.ordered in
let many = fun field owner =>
  let entries = get field [] owner in
  if std.is_record entries then ordered owner."%{field}-order" entries else entries
in
let each = std.array.flat_map in
let emit = fun context kind record group =>
  let pairs = contracts.operation-pairs group in
  let refs = std.array.dedup (std.array.map (fun pair => pair.item) pairs) in
  let legacy =
    std.array.fold_left
      (fun acc row => acc & { "%{row.item}" = row.actions })
      {}
      (many "knowledge" record)
  in
  let actions-for = fun ref =>
    if kind == "introduces" then
      []
    else if std.is_array group then
      get ref [] legacy
    else
      std.array.map
        (fun pair => pair.action)
        (std.array.filter (fun pair => pair.item == ref && pair.action != "") pairs)
  in
  std.array.map
    (fun ref =>
      let occurrence =
        context
        & {
          actions = actions-for ref,
          guidance | default = "unknown",
        }
        & (
          if std.record.has_field "changed-case" record then
            { changed-case = record.changed-case }
          else
            {}
        )
      in
      { item = ref, field = kind, use = occurrence }
    )
    (std.array.filter (std.string.is_match "^(CONCEPT|PRIN|LVL)@") refs)
in
let guidance-for = fun role =>
  if role == "guided" || role == "independent" then { guidance = role } else {}
in
let activity = fun week step =>
  let anchor = if std.string.is_match "^ACT@" step.id then step.id else "ACT@%{week}//%{step.id}" in
  let context = { plan = week, source = anchor } in
  let teaching = get "teaching" {} step in
  each
    (fun ref =>
      let role = teaching."%{ref}" in
      if role == "assume" then
        emit context "requires" {} [ref]
      else if role == "introduce" then
        emit context "introduces" {} [ref]
      else
        emit (context & guidance-for role) "practises" {} [ref]
    )
    (std.record.fields teaching)
  @ each
    (fun op =>
      let point = context & { operation = op.id, support = get "support" (get "support" "" step) op } in
      let guided = point & guidance-for op.role in
      let exposure = if get "actor" "student" step == "staff" then point & { actor = "staff" } else point in
      emit guided "requires" op (get "requires" [] op)
      @ emit exposure "introduces" op (get "introduces" [] op)
      @ emit guided "practises" op (get "practises" [] op)
    )
    (many "operations" step)
in
let scheduled = fun entry =>
  let week = entry.id in
  let lecture = get "lecture" {} entry.spec in
  let lab = get "lab" {} entry.spec in
  let exercises = std.record.values (get "exercises" {} lab) in
  let assess = fun when-checked check =>
    let point = { plan = week, source = check.id, timing = when-checked } in
    each
      (fun op =>
        let at = point & { operation = op.id, guidance = check.guidance } in
        emit at "requires" op op.requires
        @ emit at "checks" op op.assesses
      )
      (many "operations" check)
  in
  emit { plan = week, source = "%{week}/lecture" } "introduces" {} (many "introduce" lecture)
  @ each (activity week) (many "activities" lecture @ each (many "activities") exercises)
  @ each (assess "quiz-start") (many "quiz-questions" entry.spec)
  @ each (fun ex => each (assess "checkpoint") (many "checks" (get "checkpoint" {} ex))) exercises
in
fun decisions weeks =>
  let uses = each scheduled weeks in
  let ids = std.array.dedup (std.array.map (fun row => row.item) (decisions @ uses)) in
  let level = std.string.is_match "^LVL@" in
  let index = std.array.fold_left (fun acc key => acc & { "%{key}" = {} }) {} ids in
  let grouped =
    std.record.map
      (fun key _ =>
        let matches = std.array.filter (fun row => row.item == key) uses in
        let group = fun name =>
          std.array.map
            (fun row => row.use)
            (std.array.filter (fun row => row.field == name) matches)
        in
        let decision =
          std.array.fold_left
            (fun acc row =>
              if row.item == key then std.record.remove "item" row else acc
            )
            {}
            decisions
        in
        decision
        & {
          requires = group "requires",
          introduces = group "introduces",
          practises = group "practises",
          checks = group "checks",
          # Multiple operations can reveal the same target in a single prompt.
          check-sources =
            std.array.dedup (
              std.array.map
                (fun use => { plan = use.plan, source = use.source })
                checks
            ),
        }
      )
      index
  in
  {
    order = std.array.filter (fun id => !(level id)) ids,
    by-id = std.record.filter (fun id _ => !(level id)) grouped,
    levels = std.record.filter (fun id _ => level id) grouped,
  }
