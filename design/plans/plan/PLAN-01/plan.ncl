let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.prior-programming],
  },
  outcomes.expected = {
    tools = [r.tools.terminal-and-shell, r.tools.nix],
    competencies = [r.competencies.run-known-revision.indicators.start-and-check.levels.basic],
    scope = "Use the platform guide to run the local smoke check from a fresh terminal.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").setup,
  key = "setup",
  status = "draft",
  title = "A teammate cannot start the application",
  notes = "../delivery/lab-lifecycle",
  swp = "Runnable foundation",
  requires = [],
  level = "Apply",
  limit = "Use the platform guide. Defer Nix authoring and independent Git recovery.",
  lecture = import "../../../../lectures/lecture-01/session.ncl",
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
}
