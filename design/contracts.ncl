let Text = std.string.Matches "\\S" in
let Title = std.contract.Sequence [Text, std.string.Matches "^[^\\r\\n]+$"] in
let Choice = fun choices => std.contract.from_predicate (fun x => std.array.elem x choices) in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let Strings = std.contract.Sequence [Array Text, Unique] in
let ItemPattern = "^(CONCEPT|PRIN|OP)-[0-9]{3}$" in
let OperationPattern = "^OP-[0-9]{3}$" in
let ItemId = std.string.Matches ItemPattern in
let OperationId = std.string.Matches OperationPattern in
let CompetencyId = std.string.Matches "^CMP-[0-9]{3}$" in
let ToolId = std.string.Matches "^TOOL-[0-9]{3}$" in
let LocalId = std.string.Matches "^[a-zA-Z0-9_-]+$" in
let Role = Choice ["assume", "introduce", "guided", "independent", "practise"] in
let Teaching = std.contract.Sequence [
  { _ : Role },
  std.record.FieldsMatch ItemPattern,
  std.contract.from_predicate (fun r => std.record.length r > 0),
] in
let Sections = std.contract.Sequence [
  Array {heading | Title, text | Text},
  std.array.NonEmpty,
  std.contract.from_predicate (fun xs =>
    let names = std.array.map (fun s => s.heading) xs in
    names == std.array.dedup names),
] in
let Outcome = {
  id | Text,
  level | Choice ["Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"],
  requires | Strings,
  items | optional | Array ItemId | Unique,
  targets | Array CompetencyId | std.array.NonEmpty | Unique,
  action | Text,
  criterion | Text,
  limit | Text,
  rationale | Text,
} in
let Activity = {
  id | LocalId,
  actor | optional | Choice ["student", "staff"],
  minutes | std.number.PosNat,
  outcomes | Strings | std.array.NonEmpty,
  requires | optional | Strings,
  task | Text,
  support | Text,
  supplied | optional | Strings,
  decisions | optional | Strings,
  results | optional | Strings,
  teaching | optional | Teaching,
  operations | optional | Array OperationId | Unique,
  no_operation | optional | Text,
  operation_tools | optional | std.record.FieldsMatch OperationPattern
    | { _ : ToolId },
} in
{
  text = Text,
  title = Title,
  choice = Choice,
  unique = Unique,
  strings = Strings,
  key = std.string.Matches "^[a-z][a-z0-9]*(_[a-z0-9]+)*$",
  status = Choice ["current", "proposed", "retired"],
  lab_id = std.string.Matches "^LAB-[0-9]{2}$",
  lab_directory = std.string.Matches "^lab-[0-9]{2}$",
  lab_exercise_id = std.string.Matches "^EX-[0-9]{2}$",
  local_id = LocalId,
  item_id = ItemId,
  operation_id = OperationId,
  competency_id = CompetencyId,
  tool_id = ToolId,
  capabilities = std.contract.Sequence [
    std.record.FieldsMatch "^[a-z0-9_-]+$",
    { _ : Text },
  ],
  teaching = Teaching,
  sections = Sections,
  outcome = Outcome,
  activity = Activity,
}
