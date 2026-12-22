let contracts = import "../contracts.ncl" in
{
  key | contracts.key,
  title | contracts.title,
  status | contracts.status,
  definition | contracts.text,
  example | contracts.text,
  context | optional | contracts.text,
}
