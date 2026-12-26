{
  # Existing lab sources pass their imported outcome record through this helper.
  outcomes = std.function.id,
  ordered-outcomes = std.array.map (fun o => o & { id | force = "OUT:%{o.key}" }),
  resources = fun activity => std.string.join ", " activity.supplied,
}
