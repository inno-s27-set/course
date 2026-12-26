let r = import "../../../registry.ncl" in
let { activities, resources, ordered-outcomes, .. } = import "../../teaching.ncl" in
let session = import "../../../../lectures/lecture-04/session.ncl" in
let LAB = import "../../../../labs/lab-04/lab/lab.ncl" in
let { EX-01, EX-02, EX-03, .. } = LAB.exercises in
let verify = (activities EX-01)."verify-build" in
let probe = (activities EX-02).probe in
{
  quiz = "QUIZ-04",
  key = "staging",
  status = "draft",
  title = "The service responds on the VM but the laptop cannot reach it",
  notes = "../plans/networking",
  swp = "Release verification",
  requires = ["revision", "persistence"],
  level = "Analyze",
  check = "Identify the failed hop and show that the declared route and external HTTP response meet the requirement. Report checkout and running build separately. Leave identity unresolved if the build identifier is missing.",
  limit = "Use the assigned IP and port. Defer DNS administration, TLS provisioning and production operations.",
  context = "Use the [Networking example](../../../plans/networking.md#worked-example) to separate the client location from the destination address.",
  background = "Students have applied a patch and used staging in the persistence investigation.",
  materials = "%{lab.environment}. %{resources verify}. %{resources probe}. %{resources (activities EX-03).retest}.",
  help = "%{verify.support} %{EX-02.capabilities.response}",
  instructions = "%{session.problem.expected} %{EX-02.capabilities.binding} Keep the [viewer tunnel](../../../plans/networking.md#staging-access-paths) separate from direct application requests.",
  support-notes = "Send one direct HTTP request at a time. %{EX-02.capabilities.requests} %{EX-02.capabilities.events}",
  assessment-notes = "Use these as [sampled practical checks](../../../assessment/assessment.md#frequency). Record hints given. Neither adds points or a passing requirement.",
  outcomes = ordered-outcomes [
    r.outcomes.plan-04.verify-build,
    r.outcomes.plan-04.locate-failed-hop,
    r.outcomes.plan-04.verify-publication,
  ],
  lecture = session,
  lab = LAB,
}
