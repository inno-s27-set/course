# Shared contract for a CMP record. Adoption and exam coverage are independent.
let contracts = import "../contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
{
  id | contracts.competency_id,
  key | contracts.key,
  title | Cell,
  status | contracts.status,
  expected_performance | contracts.text,
  observable_evidence | contracts.strings | std.array.NonEmpty,
  evidence_notes | optional | contracts.text,
  lab_practice | contracts.text,
  exam
    | {
      coverage | contracts.choice ["Required", "Partial", "Not required"],
      summary | Cell,
      individual_evidence | contracts.text,
      minimum | contracts.text,
      area | optional | contracts.choice ["Investigation", "Evaluation"],
    }
    | std.contract.from_predicate (fun e =>
      (e.coverage == "Required") == std.record.has_field "area" e
    ),
  dependencies | contracts.text,
  permitted_support | contracts.text,
  rationale | contracts.text,
}
