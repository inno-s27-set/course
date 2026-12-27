# Hypothetical records for contract checks only.
let types = import "../../curriculum/coverage-types.ncl" in
let Review = types.Actions & types.Dependencies & types.Judgments in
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
  operations = [
    {
      at = point & { operation = "check-viewer-binding" },
      evidence = "authored",
      guidance = "guided",
      support = "Copy the entire curl command.",
      requires = [terminal],
    },
    {
      at = point & { operation = "request-loopback" },
      evidence = "authored",
      guidance = "independent",
      support = "Only the command name is supplied.",
      requires = [
        terminal,
        { item = r.tools.curl.id, source = "Probe step 2", reason = "Construct a request.", performance = "apply" },
        { item = port, source = "Probe step 2", reason = "Choose the destination port.", performance = "changed-case" },
        { item = { unresolved = "Host name resolution" }, source = "Probe step 2", reason = "Interpret a lookup failure.", performance = "explain" },
      ],
    },
  ],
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
  readings = [
    {
      assignment = "Week 4 preparation notice",
      passage = "Networking article, published port diagram",
      completion = { plan = "PLAN-04", location = "reading", timing = "before-lecture", anchor = "Before lecture" },
      evidence = "planned",
      teaches = [{ item = port, role = "introduce" }],
      requires = [
        {
          item = r.concepts.loopback-address.id,
          source = "Diagram caption",
          reason = "Recognize the local address.",
          performance = "recognize",
        }
      ],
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
