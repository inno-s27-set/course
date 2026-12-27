let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let { resources, .. } = import "../../teaching.ncl" in
let session = import "../../../../lectures/lecture-03/session.ncl" in
let LAB = import "../../../../labs/lab-03/lab/lab.ncl" in
let { EX-01, EX-02, EX-04, .. } = LAB.exercises in
let baseline = EX-01.activity.baseline in
let isolate = session.activity.isolate in
{
  inputs.assumed = {
    background = [claims.patch-application, claims.staging-deployment],
    tools = [r.tools.terminal-and-shell],
    scope = "Prior staging experience extends only to running a supplied command. Manual deployment remains unverified.",
  },
  outcomes.expected = {
    knowledge = [
      { item = r.principles.replacement-reuses-mounted-data, actions = ["apply"] },
    ],
    tools = [r.tools.docker-compose],
    scope = "Predict and verify which votes persist under a changed mount configuration.",
  },
  coverage = (import "./coverage.ncl") & { assumptions = inputs.assumed.background },
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").persistence,
  quiz = "QUIZ-03",
  key = "persistence",
  status = "draft",
  title = "Votes disappear when a container is replaced",
  swp = "Reproducible configuration",
  requires = ["setup", "revision"],
  level = "Analyze",
  limit = "Inspect supplied images and mounts. Explain automatic cleanup. Defer full manual teardown, orchestration and backup administration.",
  context = "Follow the [teaching links](#teaching-links) to see which parts of the [worked example](../../../delivery/verify-release.md#check-what-survives-container-replacement) students use.",
  background = "Students have already applied a patch and deployed a revision to staging.",
  materials = "%{lab.environment}. %{resources EX-02.activity.recover}. %{resources EX-04.activity.repair}.",
  help = "%{baseline.support} Each student operates their own instance with wiki syntax and TA help available.",
  instructions = "Lecture — %{isolate.support} Lab — %{baseline.task} Record PostgreSQL uptime before intervention.",
  support-notes = "Model [forced termination](https://docs.docker.com/reference/cli/docker/compose/kill/) only as an emergency fallback. The default signal leaves no opportunity for application cleanup.",
  assessment-notes = "These proposed prompts fit the [sampled practical checks](../../../assessment/assessment.md#frequency). Record the prediction before hints and note who chose the probe. A supplied command leaves independent probe selection untested. Neither prompt adds points or an individual passing requirement.",
  staff-tools = [r.tools.docker-compose.id, r.tools.curl.id, r.tools.lab-script.id],
  lecture = session,
  lab = LAB,
}
