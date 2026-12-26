{
  id = "PP:node-requires-nix",
  key = "node-requires-nix",
  title = "Node.js worked only through Nix in the reported setup",
  status = "reported",
  context = "Previous SET",
  observation = "In the previous SET iteration, the Node.js installation failed to work for the lab user, while the Nix version worked.",
  impact = m%"
    The user had a working alternative.
    The error, software versions, operating system, cause and recovery time are unknown.
  "%,
  proposed-solutions = "Provision VM dependencies with system-manager and provide a development shell.",
} | (import "../pain-point.ncl")
