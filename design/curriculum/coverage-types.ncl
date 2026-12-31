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
  Assumption = Claim,
  Assumptions = Array Claim,
  Prerequisites = Edges,
  Dependencies = { intrinsic | Edges },
}
