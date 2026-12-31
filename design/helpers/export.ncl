# Only contracts on relationship fields opt in to ID projection. Stop at that
# boundary before JSON serialization can expand a referenced definition.
let rec project = fun value =>
  if std.is_array value then
    std.array.map project value
  else if !std.is_record value then
    value
  else if std.record.get_or "course-export" null value == 'ReferenceId then
    value.id
  else
    std.record.map (fun _ field => project field) value
in
project
