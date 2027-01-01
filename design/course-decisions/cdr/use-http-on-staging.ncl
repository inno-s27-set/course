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
        This choice concerns the staging application.
        [Deployment](deploy-from-source.md) still uses SSH and the VM can fetch a public fork over HTTPS.

        HTTPS would protect traffic but would require a certificate for the address and an issuer the student laptop trusts.
        The university network alone does not protect session cookies from interception.
        Use synthetic data and disposable credentials unique to the lab.
      "%,
    },
    {
      heading = "Cleanup and review",
      text = m%"
        Each student has a [NixOS VM with two CPUs and 4 GB RAM](../../constraints/con/staging-vm-resources.md).
        Treat its lab artifacts as disposable once staff can [confirm the assessment result outside the VM](../../delivery/lab-lifecycle.md#vm-lifecycle).
        Revisit HTTPS before an exercise uses real accounts, private data or credentials that must survive the lab.
      "%,
    },
  ],
} | (import "../decision.ncl")
