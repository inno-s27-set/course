let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
{
  inputs.assumed = {
    background = [claims.prior-programming],
  },
  outcomes.expected = {
    knowledge = [{ item = r.concepts.shell-session, actions = ["apply"] }, { item = r.concepts.path, actions = ["apply"] }, { item = r.concepts.devshell, actions = ["apply"] }, { item = r.concepts.dictionary, actions = ["apply"] }, { item = r.principles.latest-accepted-update, actions = ["apply"] }, { item = r.concepts.standard-streams, actions = ["apply"] }, { item = r.concepts.exit-status, actions = ["apply"] }],
    tools = [r.tools.terminal-and-shell, r.tools.nix, r.tools.python-interpreter, r.tools.git],
    competencies = [r.competencies.run-known-revision.indicators.start-and-check.levels.basic, r.competencies.explain-transformation.indicators.predict-values.levels.basic, r.competencies.run-known-revision.indicators.interpret-run.levels.basic],
    scope = "Use the supplied commands locally, predict both counts and distinguish a missing script from a completed run with stale A by citing both streams and status.",
  },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").setup,
  key = "setup",
  status = "draft",
  title = "A teammate cannot start the application",
  notes = "../delivery/lab-lifecycle",
  swp = "Runnable foundation",
  requires = [],
  level = "Apply",
  limit = "Use the platform guide. Defer Nix authoring and independent Git recovery.",
  question = "Did the tally start, and did it count the latest vote?",
  materials = "Supply a platform guide, release SHA, fork URL, locked shell, tally, capture commands and reversible change.",
  background = "Assume prior programming only. Model Bash lookup and dictionary assignment before practice.",
  instructions = "Reserve 65 minutes for checkout and 45 for recovery under the [setup allocation](../../../course-decisions/cdr/allocate-lab-time.md). Lab 0 shares that allowance. Protect 25 minutes for Python and 45 for diagnosis, review and reset.",
  help = "Staff guide installation and patch application. A blocked learner may trace on paper or observe a partner while awaiting a local retry.",
  support-notes = "Record setup and recovery time separately per machine. Check the platform guide, download delays and concurrent support demand before release. These allocations remain estimates.",
  assessment-notes = "All three demonstrations are guided practice with no points. Record individual retries, unresolved blockers and partner-only steps separately. A passing switch leaves other voters and independent troubleshooting untested.",
  staff-tools = [r.tools.terminal-and-shell.id, r.tools.nix.id, r.tools.python-interpreter.id, r.tools.git.id, r.tools.github.id, r.tools.docker.id],
  lecture = import "../../../../lectures/lecture-01/session.ncl",
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
}
