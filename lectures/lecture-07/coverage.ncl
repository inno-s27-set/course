# Preserve slide order and provenance. Merging equal roles is idempotent.
# A conflict must be resolved before exporting a single role per activity.
fun material id =>
let entries = std.array.map
  (fun slide => { slide_id = slide } & material.slides."%{slide}".coverage)
  material.sections."%{id}".slides in
let combine = fun field =>
  std.array.fold_left (fun acc entry => acc & entry."%{field}") {} entries in
{
  coverage = entries,
  teaching = combine "teaching",
  operation_tools = combine "operation_tools",
}
