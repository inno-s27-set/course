{
  key = "use-http-on-staging",
  title = "Use HTTP for disposable staging exercises",
  status = "Practice labs using Caddy",
  introduction = "SET has [no production environment](../../constraints/con/deployment-access.md).",
  sections = [
    {
      heading = "Scope and tradeoff",
      text = m%"
        In labs that use [Caddy as a reverse proxy](../../delivery/trace-vote.md#why-staging-uses-caddy-as-a-reverse-proxy), serve the application over HTTP at the student's VM IP address and port on the university network.
        This choice concerns application traffic only.
        See the separate decisions on [deployment](deploy-from-source.md) and [repository access](use-practice-forks.md#access-and-review).

        HTTPS would protect traffic but would require a certificate for the address and an issuer the student laptop trusts.
        The university network alone does not protect session cookies from interception.
        Use synthetic data and disposable credentials unique to the lab.
      "%,
    },
    {
      heading = "Revisit when",
      text = "Revisit HTTPS before an exercise uses real accounts, private data or credentials that must survive the lab.",
    },
  ],
} | (import "../decision.ncl")
