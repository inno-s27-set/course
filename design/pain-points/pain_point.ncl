let contracts = import "../contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
{
  id
    | doc "Stable pain point reference in the form PP:<key>."
    | contracts.pain_point_id
    | std.contract.from_predicate (fun ref => ref == "PP:%{key}"),
  key
    | doc "Filename stem shared by the Nickel source and generated page."
    | contracts.key,
  title
    | doc "Short description of the difficulty for the heading and index."
    | Cell,
  status
    | doc "Evidence state, one of reported, corroborated or disputed."
    | std.string.Matches "^(reported|corroborated|disputed)$",
  context
    | doc "Course iteration or project in which the difficulty occurred."
    | Cell,
  observation
    | doc "Who experienced what difficulty, during which activity and how often."
    | contracts.text,
  impact
    | doc "Consequences for those affected, distinguishing estimates from observations."
    | contracts.text,
  proposed_solutions
    | doc "Proposals for addressing the difficulty and any qualifications."
    | contracts.text,
  source
    | doc "Dated evidence, its limitations and subsequent corrections or corroboration."
    | contracts.text,
}
