let contracts = import "../contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
{
  entity-type | [| 'CourseDecision |] | default = 'CourseDecision,
  id
    | doc "Stable course reference in the form CDR:<key>."
    | contracts.decision-id
    = "CDR:%{key}",
  key
    | doc "Filename stem shared by the Nickel source and generated page."
    | contracts.key,
  title
    | doc "Chosen action shown in the page heading and index."
    | Cell,
  active | Bool | default = true,
  status
    | doc "Short description of the decision's current standing for the index."
    | Cell,
  introduction
    | doc "Decision status, dates and related decisions in Markdown."
    | contracts.text,
  sections
    | doc "Ordered sections explaining the choice, tradeoffs and reasons to revisit it."
    | contracts.sections,
}
