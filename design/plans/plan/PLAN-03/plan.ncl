let r = import "../../../registry.ncl" in
let { activities, resources, .. } = import "../../teaching.ncl" in
let session = import "../../../../lectures/lecture-03/session.ncl" in
let setup = import "../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl" in
let recovery = import "../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl" in
let repair = import "../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl" in
let baseline = (activities setup).baseline in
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
  materials = "%{lab.environment}. %{resources (activities recovery).recover}. %{resources (activities repair).repair}.",
  help = "%{baseline.support} Each student operates their own instance with wiki syntax and TA help available.",
  instructions = "Lecture — %{isolate.support} Lab — %{baseline.task} Record PostgreSQL uptime before intervention.",
  support_notes = "Model [forced termination](https://docs.docker.com/reference/cli/docker/compose/kill/) only as an emergency fallback. The default signal leaves no opportunity for application cleanup.",
  assessment_notes = "These proposed prompts fit the [sampled practical checks](../../../assessment/assessment.md#frequency). Record the prediction before hints and note who chose the probe. A supplied command leaves independent probe selection untested. Neither prompt adds points or an individual passing requirement.",
  staff_tools = [r.tools.docker_compose, r.tools.curl, r.tools.lab_script],
  outcomes = (import "outcomes.ncl") r,
  lecture = session,
  checks = [
    {
      id = "recovery-demo",
      items = [r.competencies.recover_service],
      software_need = recovery.capabilities.baseline,
      tested_tools = [r.tools.docker_compose, r.tools.curl],
      kind = "Proposed demonstration",
      checkpoint = "LAB-03/EX-02/recover",
      outcomes = [r.outcomes.plan_03.service_baseline, r.outcomes.plan_03.restart_service],
      guidance = "guided",
      evidence = "Show the retry and its response, identify the running services and compare database uptime and the original record.",
      limit = "Use the supplied probes. A successful save alone cannot establish continuity.",
    },
    {
      id = "mount-demo",
      software_need = repair.capabilities.retain,
      tested_tools = [r.tools.docker_compose],
      kind = "Proposed demonstration",
      checkpoint = "LAB-03/EX-04/repair",
      outcomes = [r.outcomes.plan_03.diagnose_storage, r.outcomes.plan_03.repair_mount],
      items = [r.concepts.named_volume, r.principles.replacement_reuses_mounted_data],
      guidance = "guided",
      evidence = "Given a replacement using a different empty volume at `/data`, predict which vote remains visible. Inspect the mount and explain the result using its source and destination.",
      limit = "Supply the inspection command. Record predictions before hints. A supplied inspection command cannot establish independent probe selection. An absent vote cannot establish deletion of the original volume.",
    },
  ],
  lab = import "../../../../labs/lab-03/lab/lab.ncl",
}
