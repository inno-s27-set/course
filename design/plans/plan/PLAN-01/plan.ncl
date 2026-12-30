let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.prior-programming],
  },
  outcomes.expected = {
    knowledge.apply = [
      r.concepts.shell-session,
      r.concepts.path,
      r.concepts.devshell,
      r.concepts.dictionary,
      r.principles.latest-accepted-update,
      r.concepts.standard-streams,
      r.concepts.exit-status,
    ],
    tools = [r.tools.terminal-and-shell, r.tools.nix, r.tools.python-interpreter, r.tools.git],
    levels = [r.competencies.run-known-revision.indicators.start-and-check.levels.basic, r.competencies.explain-transformation.indicators.predict-values.levels.basic, r.competencies.run-known-revision.indicators.interpret-run.levels.basic],
    scope = m%"
      Use the supplied commands locally, predict both counts and distinguish a missing script from a completed run with stale A by citing both streams and status.
      Use the platform guide.
      Defer Nix authoring and independent Git recovery.
    "%,
  },
  key = "setup",
  status = "draft",
  requires = [],
  lecture = import "../../../../lectures/lecture-01/session.ncl",
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
}
