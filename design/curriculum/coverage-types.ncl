let c = import "../contracts.ncl" in
let Performance = c.choice ["recognize", "explain", "procedure", "apply", "changed-case", "unknown"] in
let Requirement = {
  item | c.evidence-target,
  source | c.text,
  reason | c.text,
  performance | Performance,
  scope_id | optional | c.local-id,
  scope | optional | c.text,
}
in
let Edges =
  Array {
    item | c.coverage-item,
    requires | Array Requirement | std.array.NonEmpty,
  }
in
let Claim = {
  item | c.evidence-target,
  scope | c.text,
  source | c.text,
}
in
{
  # Only claims defined by key acquire a type. Plans also allow inline background.
  Assumption = Claim & { entity-type | [| 'CoverageClaim |] | default = 'CoverageClaim },
  Assumptions = Array (Claim & { entity-type | optional | [| 'CoverageClaim |] }),
  Prerequisites = Edges,
  Dependencies = { intrinsic | Edges },
}
