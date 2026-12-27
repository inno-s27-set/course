# Hypothetical records for contract checks only.
let types = import "../../curriculum/coverage-types.ncl" in
let c = import "../../contracts.ncl" in
let Review = types.Dependencies & types.Judgments & { teaching-evidence | c.teaching-evidence } in
let r = import "../../registry.ncl" in
let port = r.concepts.published-port.id in
let shell = r.tools.terminal-and-shell.id in
let point = { plan = "PLAN-04", location = "lab", exercise = "EX-02", activity = "probe", anchor = "Try both requests" } in
let terminal = {
  item = shell,
  scope_id = "run-command",
  scope = "Run supplied commands",
  source = "Probe instructions, command block",
  reason = "Run the supplied command.",
  performance = "procedure",
}
in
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
  teaching-evidence = [terminal & { role = "assume", evidence = "authored", guidance = "guided" }],
  entry = [
    {
      item = shell,
      scope_id = "run-command",
      scope = "Run supplied commands",
      source = "Prior project setup rubric",
      justification = "Each student had to launch the server in a terminal.",
    }
  ],
  diagnostics = [
    {
      item = shell,
      scope_id = "run-command",
      scope = "Pilot pair, one supplied command",
      source = "Setup observation 1",
      observed = "One partner launched the process.",
    }
  ],
  assumptions = [
    {
      item = r.competencies.localize-reachability-failure.id,
      scope = "Locate a failed hop",
      source = "Tutor prediction",
    }
  ],
  reviews = [
    {
      source = "Probe handout",
      evidence = "authored",
      through = point,
      scope = "Both commands",
      status = "partial",
      limits = "Starter script unavailable.",
    }
  ],
} | Review
