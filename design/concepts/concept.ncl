let contracts = import "../contracts.ncl" in
{
  term | contracts.text,
  status | contracts.status,
  example | contracts.text,
  context | optional | contracts.text,
}
