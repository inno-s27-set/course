# Shared contract for EX proposals and scheduled lab records.
let Text = std.string.Matches "\\S" in
let Title = std.contract.Sequence [Text, std.string.Matches "^[^\\r\\n]+$"] in
let Choice = fun choices => std.contract.from_predicate (fun x => std.array.elem x choices) in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let Strings = std.contract.Sequence [Array Text, Unique] in
let Item = "^(CONCEPT|PRIN|OP)-[0-9]{3}$" in
let Operation = "^OP-[0-9]{3}$" in
let Role = Choice ["assume", "introduce", "guided", "independent", "practise"] in
let Teaching = std.contract.Sequence [
  { _ : Role },
  std.record.FieldsMatch Item,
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
  items | optional | Array (std.string.Matches Item) | Unique,
  targets | Array (std.string.Matches "^CMP-[0-9]{3}$") | std.array.NonEmpty | Unique,
  action | Text,
  criterion | Text,
  limit | Text,
  rationale | Text,
} in
let Activity = {
  id | std.string.Matches "^[a-zA-Z0-9_-]+$",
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
  operations | optional | Array (std.string.Matches Operation) | Unique,
  no_operation | optional | Text,
  operation_tools | optional | std.record.FieldsMatch Operation
    | { _ : std.string.Matches "^TOOL-[0-9]{3}$" },
} in
let Proposal = {
  title | Title,
  description | optional | Text,
  sections | Sections,
  teaching | Teaching,
} in
let Lab = {
  title | Title,
  description | optional | Text,
  sections | optional | Sections,
  lab | std.string.Matches "^lab-[0-9]{2}$",
  implementation | Choice ["draft", "implemented"],
  directory | optional | Text,
  capabilities | std.record.FieldsMatch "^[a-z0-9_-]+$" | { _ : Text },
  outcomes | optional | Array Outcome,
  activities | Array Activity | std.array.NonEmpty,
} in
std.contract.custom (fun label value =>
  std.contract.check (if std.record.has_field "lab" value then Lab else Proposal) label value)
