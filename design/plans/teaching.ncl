# Keep the original arrays for scheduling. Select shared text by stable names.
let index = fun key =>
  std.array.fold_left (fun entries entry => entries & { "%{key entry}" = entry }) {}
in
{
  outcomes = fun definitions => index (fun o => o.key) (definitions (import "../registry.ncl")),
  activities = fun source => index (fun a => a.id) source.activities,
  resources = fun activity => std.string.join ", " activity.supplied,
}
