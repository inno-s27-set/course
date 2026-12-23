let c = import "../contracts.ncl" in
std.contract.Sequence [
  {
    key | c.key,
    title | c.title,
    kind | std.string.Matches "^[A-Za-z][A-Za-z0-9_]*$",
    status | c.status,
    group | c.choice ["lab", "environment", "supplied", "candidate", "stack"],
    order | std.number.PosNat,
    setup | optional | c.text,
    example | optional | c.text,
    description | optional | c.text,
    index_note | optional | c.title,
  },
  std.contract.from_predicate (fun tool =>
    let has = fun field => std.record.has_field field tool in
    (has "setup" == has "example") &&
    (has "setup" != has "description")),
]
