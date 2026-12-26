{
  id = "PP:node_requires_nix",
  key = "node_requires_nix",
  title = "Node.js worked only through Nix in the reported setup",
  status = "reported",
  context = "Previous SET",
  observation = "In the previous SET iteration, the Node.js installation failed to work for the lab user, while the Nix version worked.",
  impact = m%"
    The user had a working alternative.
    The account gives no error, versions, operating system, cause or recovery time.
  "%,
  proposed_solutions = "Provision VM dependencies with system-manager and provide a development shell.",
  source = m%"
    [Retrospective](../README.md#source-and-scope), entry 08 at line 477, reviewed 2026-12-21.
    The event date and prevalence are unknown.
  "%,
} | (import "../pain_point.ncl")
