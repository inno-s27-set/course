# Hypothetical records for contract checks only.
let types = import "../../curriculum/coverage-types.ncl" in
let r = import "../../registry.ncl" in
let port = r.concepts.published-port.id in
{
  intrinsic = [
    {
      item = r.principles.loopback-only-publication.id,
      requires = [
        {
          item = port,
          source = "Networking article, loopback-only publication",
          reason = "Explain which host binding restricts access.",
          performance = "explain",
        }
      ],
    }
  ],
} | types.Dependencies
