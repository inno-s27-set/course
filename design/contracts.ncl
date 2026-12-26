let Text = std.string.Matches "\\S" in
let Title = std.contract.Sequence [Text, std.string.Matches "^[^\\r\\n]+$"] in
let Choice = fun choices => std.contract.from_predicate (fun x => std.array.elem x choices) in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let Strings = std.contract.Sequence [ Array Text, Unique] in
let Segment = "[a-z][a-z0-9]*(_[a-z0-9]+)*" in
let TopicPath = "%{Segment}(/%{Segment})*" in
let ItemPattern = "^(((CONCEPT|PRIN)@TOPIC:%{TopicPath}//%{Segment})|CMP:%{Segment})$" in
# Registry terms carry metadata. Keep references as IDs in exported plans and labs.
let Reference = fun pattern =>
  std.contract.custom (fun label value =>
    let id = if std.is_record value then value.id else value in
    std.contract.check (std.string.Matches pattern) label id
  )
in
let ItemId = Reference ItemPattern in
let CompetencyId = std.string.Matches "^CMP:%{Segment}$" in
let ToolId = Reference "^TOOL@TOPIC:%{TopicPath}//%{Segment}$" in
let LocalId = std.string.Matches "^[a-zA-Z0-9_-]+$" in
let Role = Choice ["assume", "introduce", "guided", "independent", "practise"] in
let Teaching =
  std.contract.Sequence [
    { _ : Role },
    std.record.FieldsMatch ItemPattern,
  ]
in
let Sections =
  std.contract.Sequence [
    Array { heading | Title, text | Text },
    std.array.NonEmpty,
    std.contract.from_predicate (fun xs =>
      let names = std.array.map (fun s => s.heading) xs in
      names == std.array.dedup names
    ),
  ]
in
let OutcomeId = std.string.Matches "^OUT-[0-9]{2}$" in
let OutcomeRef = std.string.Matches "^(OUT@PLAN-[0-9]{2}//)?OUT-[0-9]{2}$" in
let Outcome = {
  key | optional | std.string.Matches "^[a-z][a-z0-9]*(_[a-z0-9]+)*$",
  id | OutcomeId,
  level | Choice ["Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"],
  requires | Array OutcomeRef | Unique,
  items | optional | Array ItemId | Unique,
  targets | Array CompetencyId | std.array.NonEmpty | Unique,
  action | Text,
  criterion | Text,
  limit | Text,
  rationale | Text,
}
in
let Operation = {
  # `key` is the local slug; `id` is that slug or the full OP@ identity.
  key | optional | std.string.Matches "^[a-z][a-z0-9]*(-[a-z0-9]+)*$",
  id
    | std.string.Matches "^([a-z][a-z0-9]*(-[a-z0-9]+)*|OP@(PLAN|LAB)-[0-9]{2}//(EX-[0-9]{2}//)?ACT:[a-z][a-z0-9_-]*//[a-z][a-z0-9]*(-[a-z0-9]+)*)$",
  action | Title,
  result | Title,
  role | Role,
  tools | optional | Array ToolId | Unique,
  requires | optional | Array ItemId | Unique,
  introduces | optional | Array ItemId | Unique,
  practises | optional | Array ItemId | Unique,
}
in
let Problem = {
  kind | [| 'Problem |] | default = 'Problem,
  context | Text,
  observed | Text,
  expected | Text,
  stakes | Text,
}
in
let Activity = {
  problem | optional | Problem,
  # `key` is the local slug; `id` is that slug or the full ACT@ identity.
  key | optional | std.string.Matches "^[a-z][a-z0-9]*(-[a-z0-9]+)*$",
  id
    | std.string.Matches "^([a-z][a-z0-9]*(-[a-z0-9]+)*|ACT@(PLAN|LAB)-[0-9]{2}//(EX-[0-9]{2}//)?[a-z][a-z0-9_-]*)$",
  actor | optional | Choice ["student", "staff"],
  minutes | std.number.PosNat,
  outcomes | Array OutcomeRef | Unique | std.array.NonEmpty,
  requires | optional | Strings,
  task | Text,
  support | Text,
  supplied | optional | Strings,
  decisions | optional | Strings,
  results | optional | Strings,
  teaching | optional | Teaching,
  operations | Array Operation | std.array.NonEmpty,
}
in
let BopppsPhase =
  Choice [
    "Bridge",
    "Objective",
    "Pre-assessment",
    "Participatory",
    "Post-assessment",
    "Summary",
  ]
in
let SlideCoverage = {
  subject | String,
  method | String,
  level | [| 'Remember, 'Understand, 'Apply, 'Analyze, 'Evaluate, 'Create |],
  teaching | Teaching | default = {},
  boppps | optional | BopppsPhase,
  connection | String | optional,
  tradeoff | optional,
}
in
let Slide = {
  id | LocalId,
  teaching | Teaching | default = {},
  boppps | optional | BopppsPhase,
}
in
{
  text = Text,
  title = Title,
  choice = Choice,
  unique = Unique,
  strings = Strings,
  key = std.string.Matches "^[a-z][a-z0-9]*(_[a-z0-9]+)*$",
  status = Choice ["current", "proposed", "retired"],
  lab_id = std.string.Matches "^LAB-[0-9]{2}$",
  lab_exercise_id = std.string.Matches "^EX-[0-9]{2}$",
  # An exercise `id` is its local EX-NN key or the full EX@ identity.
  lab_exercise_ref = std.string.Matches "^(EX-[0-9]{2}|EX@LAB-[0-9]{2}//EX-[0-9]{2})$",
  local_id = LocalId,
  item_id = ItemId,
  operation = Operation,
  competency_id = CompetencyId,
  assumption_id = std.string.Matches "^ASM:%{Segment}$",
  constraint_id = std.string.Matches "^CON:%{Segment}$",
  pain_point_id = std.string.Matches "^PP:%{Segment}$",
  tos_id = std.string.Matches "^TOS:%{Segment}$",
  risk_id = std.string.Matches "^RISK:%{Segment}$",
  decision_id = std.string.Matches "^CDR:%{Segment}$",
  tool_id = ToolId,
  capabilities =
    std.contract.Sequence [
      std.record.FieldsMatch "^[a-z0-9_-]+$",
      { _ : Text },
    ],
  teaching = Teaching,
  slide = Slide,
  slide_coverage = SlideCoverage,
  boppps_phase = BopppsPhase,
  sections = Sections,
  outcome = Outcome,
  problem = Problem,
  activity = Activity,
  check = {
    id | LocalId,
    kind | Text,
    outcomes | Array OutcomeRef | Unique | std.array.NonEmpty,
    evidence | Text,
    limit | Text,
    checkpoint | optional | LocalId,
    items | optional | Array ItemId | Unique,
    guidance | optional | Text,
    tested_tools | optional | Array ToolId | Unique,
    software_need | optional | Text,
    no_software | optional | Text,
  },
}
