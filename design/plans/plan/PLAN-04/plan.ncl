let r = import "../../../registry.ncl" in
let { activities, resources, .. } = import "../../teaching.ncl" in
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
  support_notes = "Send one direct HTTP request at a time. %{EX-02.capabilities.requests} %{EX-02.capabilities.events}",
  assessment_notes = "Use these as [sampled practical checks](../../../assessment/assessment.md#frequency). Record hints given. Neither adds points or a passing requirement.",
  outcomes = (import "outcomes.ncl") r,
  lecture = session,
  checks = [
    {
      id = "build-demo",
      items = [r.competencies.verify_deployment],
      software_need = "%{EX-01.capabilities.baseline} Include a missing-ID control.",
      kind = "Proposed demonstration",
      checkpoint = "LAB-04/EX-01/verify-build",
      outcomes = [r.outcomes.plan_04.verify_build],
      guidance = "guided",
      evidence = "Show the VM identity, checkout and running revision. Explain which observation establishes what is serving requests.",
      limit = "Supply the commands. A matching checkout alone is insufficient.",
    },
    {
      id = "route-demo",
      software_need = "%{EX-03.capabilities.binding} %{EX-03.capabilities.requests} Match the fresh laptop response to its application event.",
      kind = "Proposed demonstration",
      checkpoint = "LAB-04/EX-03/retest",
      outcomes = [r.outcomes.plan_04.locate_failed_hop, r.outcomes.plan_04.verify_publication],
      items = [r.concepts.loopback_address, r.concepts.published_port, r.principles.loopback_only_publication],
      guidance = "guided",
      evidence = "Identify whose loopback the SSH shell uses and explain all three initial results from the original binding. Show both bindings after repair, the poll ID from the direct laptop request and its matching event. If only the laptop failed while the VM still reached its assigned IP, explain why loopback alone would no longer fit and choose the next check.",
      limit = "Provide the host diagram and prepared view. A working tunnel cannot establish direct access.",
    },
  ],
  lab = LAB,
}
