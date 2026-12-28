let r = import "../../registry.ncl" in
{
  reference = "delivery/lab-lifecycle.md",
  materials = "Supply a platform guide, release SHA, fork URL, locked shell, tally, capture commands and reversible change.",
  help = m%"
    Staff guide installation and patch application.
    A blocked learner may trace on paper or observe a partner while awaiting a local retry.
  "%,
  instructions = m%"
    Model Bash lookup and dictionary assignment before practice.
    Lab 0 shares the [setup allocation](../../../course-decisions/cdr/allocate-lab-time.md) with checkout and recovery.
  "%,
  delivery = (import "../../delivery/lab-guidance.ncl").lab-01,
  assessment = (import "../../assessment/lab-guidance.ncl").lab-01,
  staff-tools = {
    "ACT@LAB-01//EX-01//checkout" = [r.tools.github.id, r.tools.git.id, r.tools.terminal-and-shell.id, r.tools.nix.id, r.tools.python-interpreter.id],
    "ACT@LAB-01//EX-01//recover" = [r.tools.terminal-and-shell.id, r.tools.python-interpreter.id, r.tools.docker.id, r.tools.nix.id],
    "ACT@LAB-01//EX-02//trace" = [r.tools.terminal-and-shell.id, r.tools.python-interpreter.id],
    "ACT@LAB-01//EX-03//capture" = [r.tools.python-interpreter.id, r.tools.terminal-and-shell.id],
    "ACT@LAB-01//EX-03//compare" = [r.tools.terminal-and-shell.id, r.tools.python-interpreter.id, r.tools.git.id],
  },
}
