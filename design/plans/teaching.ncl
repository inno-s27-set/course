# Keep the original arrays for scheduling. Select shared text by stable names.
let index = fun key =>
  std.array.fold_left (fun entries entry => entries & { "%{key entry}" = entry }) {}
in
{
  # Existing lab sources pass their imported outcome record through this helper.
  outcomes = std.function.id,
  ordered-outcomes = std.array.map (fun o => o & { id | force = "OUT:%{o.key}" }),
  activities = fun source =>
    index
      (fun a => if std.record.has_field "key" a then a.key else a.id)
      source.activities,
  resources = fun activity => std.string.join ", " activity.supplied,
}
