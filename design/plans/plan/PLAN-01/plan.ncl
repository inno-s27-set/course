let r = import "../../../registry.ncl" in
{
  coverage = import "./coverage.ncl",
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").setup,
  check-evidence = [
    {
      item = r.tools.python-interpreter.id,
      role = "check",
      evidence = "planned",
      performance = "procedure",
      guidance = "guided",
      anchor = "Week 1 boundary",
      timing = "week-end",
      locator = "check, limit",
      scope = "Locate Python and run the tally check",
      support = m%"
        Platform guide permitted.
        Record partner-only steps.
      "%,
    },
    {
      item = { unresolved = "Executable lookup on PATH" },
      role = "check",
      evidence = "planned",
      performance = "procedure",
      guidance = "guided",
      anchor = "Week 1 boundary",
      timing = "week-end",
      source = "design/delivery/lab-lifecycle.md#L35-L44",
      scope = "Locate the selected executable",
      support = m%"
        TA requests a fresh terminal.
        Project instructions allowed.
      "%,
    },
    {
      item = r.tools.docker.id,
      role = "check",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "Week 1 boundary",
      timing = "week-end",
      source = "design/delivery/lab-lifecycle.md#L35-L44",
      scope = "Distinguish an unavailable daemon from an inactive shell",
      support = m%"
        Proposed individual setup comparison.
        Quiz timing unspecified.
      "%,
    },
    {
      item = r.tools.docker.id,
      role = "check",
      evidence = "planned",
      performance = "procedure",
      guidance = "guided",
      anchor = "Week 1 boundary",
      timing = "week-end",
      source = "design/assessment/assessment.md#L670-L688",
      scope = "Reach the daemon",
      support = "Proposed local script reports blocked checks separately.",
    },
    {
      item = r.tools.nix.id,
      role = "check",
      evidence = "planned",
      performance = "procedure",
      guidance = "guided",
      anchor = "Week 1 boundary",
      timing = "week-end",
      source = "design/assessment/assessment.md#L670-L688",
      scope = "Activate the shell",
      support = "Local readiness and CI are separate.",
    },
  ],
  key = "setup",
  status = "draft",
  title = "A teammate cannot start the application",
  notes = "../delivery/lab-lifecycle",
  swp = "Runnable foundation",
  requires = [],
  level = "Apply",
  check = "Locate a tool inside the shell and run the Python tally check for a switch from A to B from a fresh checkout. Record any step completed only on a partner’s machine.",
  limit = "Use the platform guide. Defer Nix authoring and independent Git recovery.",
  lecture = import "../../../../lectures/lecture-01/session.ncl",
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
}
