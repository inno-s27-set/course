# Registry inputs must load before the generated operation ID index exists.
let Text = std.string.Matches "\\S" in
let Title = std.contract.Sequence [Text, std.string.Matches "^[^\\r\\n]+$"] in
let Choice = fun choices => std.contract.from_predicate (fun x => std.array.elem x choices) in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let Strings = std.contract.Sequence [ Array Text, Unique] in
let Segment = "[a-z][a-z0-9]*(-[a-z0-9]+)*" in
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
let LocalId = std.string.Matches "^%{Segment}$" in
# Compare the sorted order with the unique record fields. This also rejects duplicates.
let Order = fun entries =>
  std.contract.Sequence [
    Array LocalId,
    std.array.NonEmpty,
    std.contract.from_predicate (fun xs => std.array.sort std.string.compare xs == std.record.fields entries),
  ]
in
{
  text = Text,
  title = Title,
  choice = Choice,
  unique = Unique,
  strings = Strings,
  key = LocalId,
  competency-id = CompetencyId,
  tool-id = ToolId,
  item-id = ItemId,
  order = Order,
  segment = Segment,
  topic-path = TopicPath,
  item-pattern = ItemPattern,
  reference = Reference,
  status = Choice ["current", "proposed", "retired"],
  key-fields = std.record.FieldsMatch "^%{Segment}$",
}
