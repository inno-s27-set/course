let contracts = import "../contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
{
  entity-type | [| 'SuccessThreshold |] | default = 'SuccessThreshold,
  id
    | doc "Stable goal reference in the form TOS:<key>."
    | contracts.tos-id
    = "TOS:%{key}",
  key | contracts.key,
  title | Cell,
  status | std.string.Matches "^(proposed|mandatory|retired)$",
  iteration | Cell,
  reviewer | Cell,
  failure | contracts.text,
  success | contracts.text,
  goal | contracts.text,
  rationale | contracts.text,
  evidence-collection | contracts.text,
  evaluation | contracts.text,
}
