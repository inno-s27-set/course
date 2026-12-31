let contracts = import "../contracts.ncl" in
std.contract.Sequence [
  {
    entity-type | [| 'Constraint |] | default = 'Constraint,
    id
      | doc "Stable course reference in the form CON:<key>."
      | contracts.constraint-id
      = "CON:%{key}",
    key
      | doc "Filename stem shared by the Nickel source and its generated page."
      | contracts.key,
    title
      | doc "Short name for the constraint in the page heading and index."
      | contracts.title,
    topic
      | doc "Section of the course constraints index where this record appears."
      | contracts.choice ["Students and outcomes", "Time and staffing", "Environment and assessment"],
    status
      | doc "Whether the limit still applies. Keep retired IDs for existing references."
      | contracts.choice ["active", "retired"],
    origin
      | doc "Required for active records. Use given for confirmed conditions or requirements and derived for limits that follow from other constraints, assumptions or the current plan."
      | optional
      | contracts.choice ["given", "derived"],
    body
      | doc "Markdown explaining the limit and its effect on the course. State the given conditions or link the premises of a derived limit."
      | contracts.text,
  },
  std.contract.from_predicate (fun c =>
    c.status == "retired" || std.record.has_field "origin" c
  ),
]
