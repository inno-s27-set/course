# Shared contract for a CMP record. Adoption and exam coverage are independent.
let Text = std.string.Matches "\\S" in
let Cell = std.contract.Sequence [Text, std.string.Matches "^[^|\\r\\n]+$"] in
let Choice = fun options => std.contract.from_predicate (fun x => std.array.elem x options) in
{
  key | std.string.Matches "^[a-z][a-z0-9]*(_[a-z0-9]+)*$",
  title | Cell,
  status | Choice ["current", "proposed", "retired"],
  expected_performance | Text,
  observable_evidence | Array Text | std.array.NonEmpty
    | std.contract.from_predicate (fun xs => xs == std.array.dedup xs),
  evidence_notes | optional | Text,
  lab_practice | Text,
  exam | {
    coverage | Choice ["Required", "Partial", "Not required"],
    summary | Cell,
    individual_evidence | Text,
    minimum | Text,
    area | optional | Choice ["Investigation", "Evaluation"],
  } | std.contract.from_predicate (fun e =>
    (e.coverage == "Required") == std.record.has_field "area" e),
  dependencies | Text,
  permitted_support | Text,
  rationale | Text,
}
