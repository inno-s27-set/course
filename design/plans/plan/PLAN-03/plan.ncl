let r = import "../../../registry.ncl" in
let { activities, resources, ordered-outcomes, .. } = import "../../teaching.ncl" in
let session = import "../../../../lectures/lecture-03/session.ncl" in
let LAB = import "../../../../labs/lab-03/lab/lab.ncl" in
let { EX-01, EX-02, EX-04, .. } = LAB.exercises in
let baseline = (activities EX-01).baseline in
let isolate = (activities session).isolate in
{
  quiz = "QUIZ-03",
  key = "persistence",
  status = "draft",
  title = "Votes disappear when a container is replaced",
  notes = "../plans/containers",
  swp = "Reproducible configuration",
  requires = ["setup", "revision"],
  level = "Analyze",
  check = "Given a changed mount, predict which record survives replacement and use the observed storage path to explain the result.",
  limit = "Inspect supplied images and mounts. Explain automatic cleanup. Defer full manual teardown, orchestration and backup administration.",
  context = "Follow the [teaching links](#teaching-links) to see which parts of the [worked example](../../../plans/containers.md#worked-example) students use.",
  background = "Students have already applied a patch and deployed a revision to staging.",
  materials = "%{lab.environment}. %{resources (activities EX-02).recover}. %{resources (activities EX-04).repair}.",
  help = "%{baseline.support} Each student operates their own instance with wiki syntax and TA help available.",
  instructions = "Lecture — %{isolate.support} Lab — %{baseline.task} Record PostgreSQL uptime before intervention.",
  support-notes = "Model [forced termination](https://docs.docker.com/reference/cli/docker/compose/kill/) only as an emergency fallback. The default signal leaves no opportunity for application cleanup.",
  assessment-notes = "These proposed prompts fit the [sampled practical checks](../../../assessment/assessment.md#frequency). Record the prediction before hints and note who chose the probe. A supplied command leaves independent probe selection untested. Neither prompt adds points or an individual passing requirement.",
  staff-tools = [r.tools.docker-compose.id, r.tools.curl.id, r.tools.lab-script.id],
  outcomes = ordered-outcomes [
    r.outcomes.plan-03.service-baseline,
    r.outcomes.plan-03.restart-service,
    r.outcomes.plan-03.diagnose-storage,
    r.outcomes.plan-03.repair-mount,
  ],
  lecture = session,
  lab = LAB,
}
