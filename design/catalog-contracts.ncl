# Registry inputs must load before the generated operation ID index exists.
let Text = std.string.Matches "\\S" in
let Title = std.contract.Sequence [Text, std.string.Matches "^[^\\r\\n]+$"] in
let Choice = fun choices => std.contract.from_predicate (fun x => std.array.elem x choices) in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let Strings = std.contract.Sequence [ Array Text, Unique] in
let Segment = "[a-z][a-z0-9]*(-[a-z0-9]+)*" in
let TopicPath = "%{Segment}(/%{Segment})*" in
let ItemPattern = "^(((CONCEPT|PRIN)@TOPIC:%{TopicPath}//%{Segment})|CMP:%{Segment})$" in
# A reference keeps the authored record. Only explicitly marked relationships
# become IDs in the export helper, never the registry definitions themselves.
let Reference = fun pattern =>
  std.contract.from_predicate (fun value =>
    std.is_record value
    && std.record.has_field "id" value
    && std.string.is_match pattern value.id
    && (
      if std.string.is_match "^CONCEPT@" value.id then
        value.kind == "concept"
      else if std.string.is_match "^PRIN@" value.id then
        value.kind == "principle"
      else if std.string.is_match "^TOOL@" value.id then
        value.kind == "tool"
      else if std.string.is_match "^CMP:" value.id then
        !(std.record.has_field "kind" value) && value.id == "CMP:%{value.key}"
      else
        !(std.record.has_field "kind" value) && std.record.has_field "performance" value
    )
  )
in
let ExportId =
  std.contract.custom (fun _ value =>
    'Ok (value & { course-export | not_exported = 'ReferenceId })
  )
in
let UniqueRefs =
  std.contract.from_predicate (fun refs =>
    let ids = std.array.map (fun ref => ref.id) refs in
    ids == std.array.dedup ids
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
  export-id = ExportId,
  unique-refs = UniqueRefs,
  # Use only at an export or index boundary, after validating each teaching list.
  teaching-map = std.array.fold_left (fun acc link => acc & { "%{link.item.id}" = link.role }) {},
  status = Choice ["current", "proposed", "retired"],
  key-fields = std.record.FieldsMatch "^%{Segment}$",
}
