let r = import "../registry.ncl" in
let shared = fun terms =>
  std.array.flat_map
    (fun term =>
      if std.record.has_field "prerequisites" term then
        [{ item = term.id, requires = term.prerequisites }]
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
