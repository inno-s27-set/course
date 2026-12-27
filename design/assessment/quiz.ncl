let contracts = import "../contracts.ncl" in
{
  checks
    | Array {
      week | std.number.PosNat,
      competency | String,
      level | String,
      action | String,
      sampling
        | optional
        | {
          performance | contracts.performance,
          guidance | contracts.guidance,
          scope | contracts.text,
          support | contracts.text,
        },
    },
}
