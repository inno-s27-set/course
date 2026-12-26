let contracts = import "../contracts.ncl" in
std.contract.Sequence [
  {
    id | contracts.constraint_id,
    key | contracts.key,
    title | contracts.title,
    topic | contracts.choice ["Students and outcomes", "Time and staffing", "Environment and assessment"],
    status | contracts.choice ["active", "retired"],
    origin | optional | contracts.choice ["given", "derived"],
    body | contracts.text,
  },
  std.contract.from_predicate (fun c =>
    c.status == "retired" || std.record.has_field "origin" c
  ),
]
