let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let session = import "../../../../lectures/lecture-04/session.ncl" in
let LAB = import "../../../../labs/lab-04/lab/lab.ncl" in
{
  inputs.assumed = {
    background = [claims.staging-patch, claims.inspect-container],
    tools = [r.tools.terminal-and-shell],
    scope = "Prior staging experience extends only to running a supplied command. Manual deployment remains unverified.",
  },
  outcomes.expected = {
    knowledge = [
      { item = r.principles.loopback-only-publication, actions = ["apply"] },
    ],
    tools = [r.tools.ssh],
    competencies = [r.competencies.run-known-revision.indicators.identify-checkout.levels.basic],
    scope = m%"
      Match the staging checkout to the intended revision and explain which path each probe tests.
      Use the assigned IP and port.
      Defer DNS administration, TLS provisioning and production operations.
    "%,
  },
  quiz = "QUIZ-04",
  key = "staging",
  status = "draft",
  requires = ["revision", "persistence"],
  context = "Use the [Networking example](../../../delivery/verify-release.md#locate-a-failed-connection-from-the-laptop) to separate the client location from the destination address.",
  lecture = session,
  lab = LAB & { instructor = (import "../../../labs/instructor/lab-04.ncl") session LAB },
}
