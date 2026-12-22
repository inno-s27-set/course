let shared = import "../exercises/shared.ncl" in
{
  id | std.string.Matches "^EX-[0-9]{2}$",
  student | { title | shared.title, sections | shared.sections },
  requires | Array (std.string.Matches "^(CONCEPT|PRIN|OP)-[0-9]{3}$") | shared.unique,
  outcomes | Array shared.outcome | std.array.NonEmpty,
  activities | Array shared.activity | std.array.NonEmpty,
  capabilities | std.record.FieldsMatch "^[a-z0-9_-]+$" | { _ : shared.text },
  instructor | { evidence | Array shared.text | std.array.NonEmpty, notes | optional | shared.text },
}
