let contracts = import "../contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
let Rating = std.string.Matches "^(low|medium|high)$" in
{
  id
    | doc "Stable risk reference in the form RISK:<key>."
    | contracts.risk_id
    | std.contract.from_predicate (fun ref => ref == "RISK:%{key}"),
  key
    | doc "Filename stem shared by the Nickel source and generated page."
    | contracts.key,
  title
    | doc "Short description of the risk for the page heading and index."
    | Cell,
  status
    | doc "Review state, one of open, monitoring or closed."
    | std.string.Matches "^(open|monitoring|closed)$",
  iteration
    | doc "Course iteration to which this assessment applies."
    | Cell,
  owner
    | doc "Role responsible for review, indicating any vacancy."
    | Cell,
  likelihood
    | doc "How likely the event is under the current plan (low, medium or high)."
    | Rating,
  impact
    | doc "Severity of the consequences (low, medium or high)."
    | Rating,
  event
    | doc "What could happen, under which conditions and what would suffer."
    | contracts.text,
  likelihood_reason
    | doc "Evidence and uncertainty behind the likelihood rating."
    | contracts.text,
  impact_reason
    | doc "Consequences for delivery, constraints or goals supporting the impact rating."
    | contracts.text,
  review_trigger
    | doc "Observable signal that calls for reassessment and where to check it."
    | contracts.text,
  prevention
    | doc "Steps proposed to reduce the chance of the event."
    | contracts.text,
  contingency
    | doc "Action to take if the event occurs."
    | contracts.text,
  verification
    | doc "How to test the proposed response and collect evidence."
    | contracts.text,
  remaining_exposure
    | doc "What could still go wrong after the response."
    | contracts.text,
  next_review
    | doc "When to reassess the risk and which tasks provide evidence."
    | contracts.text,
}
