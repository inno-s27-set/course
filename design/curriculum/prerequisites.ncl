let r = import "../registry.ncl" in
# Wiki prerequisites currently supply term IDs. Resolve them at the wiki boundary.
let terms = std.record.values r.concepts @ std.record.values r.principles @ std.record.values r.tools in
let resolve = fun requirement =>
  if std.is_string requirement.item then
    let matches = std.array.filter (fun term => term.id == requirement.item) terms in
    std.record.update "item" (std.array.at 0 matches) requirement
  else
    requirement
in
let shared = fun terms =>
  std.array.flat_map
    (fun term =>
      if std.record.has_field "prerequisites" term then
        [{ item = term, requires = std.array.map resolve term.prerequisites }]
      else
        []
    )
    (std.record.values terms)
in
{
  intrinsic =
    shared r.concepts
    @ shared r.principles
    @ shared r.tools
    @ (import "competencies.ncl").prerequisites,
} | (import "coverage-types.ncl").Dependencies
