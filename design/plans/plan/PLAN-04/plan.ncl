let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let { resources, .. } = import "../../teaching.ncl" in
let session = import "../../../../lectures/lecture-04/session.ncl" in
let LAB = import "../../../../labs/lab-04/lab/lab.ncl" in
let { EX-01, EX-02, EX-03, .. } = LAB.exercises in
let verify = EX-01.activity."verify-build" in
let probe = EX-02.activity.probe in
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
    scope = "Match the staging checkout to the intended revision and explain which path each probe tests.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").staging,
  quiz = "QUIZ-04",
  key = "staging",
  status = "draft",
  title = "The service responds on the VM but the laptop cannot reach it",
  swp = "Release verification",
  requires = ["revision", "persistence"],
  level = "Analyze",
  limit = "Use the assigned IP and port. Defer DNS administration, TLS provisioning and production operations.",
  context = "Use the [Networking example](../../../delivery/verify-release.md#locate-a-failed-connection-from-the-laptop) to separate the client location from the destination address.",
  background = "Students have applied a patch and used staging in the persistence investigation.",
  materials = "%{lab.environment}. %{resources verify}. %{resources probe}. %{resources EX-03.activity.retest}.",
  help = "%{verify.support} %{EX-02.capabilities.response}",
  instructions = "%{session.problem.expected} %{EX-02.capabilities.binding} Keep the [viewer tunnel](../../../delivery/verify-release.md#staging-access-paths) separate from direct application requests.",
  support-notes = "Send one direct HTTP request at a time. %{EX-02.capabilities.requests} %{EX-02.capabilities.events}",
  assessment-notes = "Use these as [sampled practical checks](../../../assessment/assessment.md#frequency). Record hints given. Neither adds points or a passing requirement.",
  lecture = session,
  lab = LAB,
}
