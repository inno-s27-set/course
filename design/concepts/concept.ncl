let Text = std.string.Matches "\\S" in
{
  key | std.string.Matches "^[a-z][a-z0-9]*(_[a-z0-9]+)*$",
  title | Text | std.string.Matches "^[^\\r\\n]+$",
  status | std.contract.from_predicate (fun x => std.array.elem x ["current", "proposed", "retired"]),
  definition | Text,
  example | Text,
  context | optional | Text,
}
