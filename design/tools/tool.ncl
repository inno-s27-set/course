let c = import "../contracts.ncl" in
{
  key | c.key,
  title | c.title,
  kind | std.string.Matches "^[A-Za-z][A-Za-z0-9_]*$",
  status | c.status,
  group | c.choice ["lab", "environment", "supplied", "candidate", "stack"],
  order | std.number.PosNat,
  description | c.text,
}
