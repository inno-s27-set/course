let r = import "../../registry.ncl" in
{
  reference = "delivery/collaboration.md",
  materials = "Provide the two-commit release, reviewer, marked Actions logs, staging URL, SSH access and evidence columns.",
  help = m%"
    Model a response row and mark the checkout step.
    Arrange a replacement reviewer or prepared fork and record missing individual steps.
  "%,
  instructions = m%"
    Repeat Week 1 startup and the latest-choice rule before comparing Git and process IDs.
    Include fork and VM access, the quiz and submission in the shared routine.
  "%,
  delivery = (import "../../delivery/lab-guidance.ncl").lab-02,
  assessment = (import "../../assessment/lab-guidance.ncl").lab-02,
  staff-tools = {
    "ACT@LAB-02//EX-01//baseline" = [r.tools.terminal-and-shell.id, r.tools.git.id, r.tools.python-interpreter.id, r.tools.browser.id],
    "ACT@LAB-02//EX-02//trace" = [r.tools.terminal-and-shell.id, r.tools.python-interpreter.id, r.tools.browser.id, r.tools.git.id],
    "ACT@LAB-02//EX-03//review" = [r.tools.terminal-and-shell.id, r.tools.git.id, r.tools.python-interpreter.id, r.tools.browser.id, r.tools.github.id, r.tools.github-actions.id],
    "ACT@LAB-02//EX-04//staging" = [r.tools.terminal-and-shell.id, r.tools.git.id, r.tools.github.id, r.tools.github-actions.id, r.tools.ssh.id, r.tools.python-interpreter.id, r.tools.browser.id],
  },
}
