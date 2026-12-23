let r = import "../../../registry.ncl" in
let session = import "../../../../lectures/lecture-03/session.ncl" in
let alignment = {
  "isolate" = ["W3-01"],
  "layers" = ["W3-02"],
  "predict-storage" = ["W3-02"],
  "predict-source" = ["W3-02"],
} in
{
  quiz = "QUIZ-03",
  key = "persistence",
  status = "draft",
  problem_id = "PROB-001",
  title = "Votes disappear when a container is replaced",
  notes = "../topics/containers",
  swp = "Reproducible configuration",
  requires = ["setup", "revision"],
  level = "Analyze",
  check = "Given a changed mount, predict which record survives replacement and use the observed storage path to explain the result.",
  limit = "Inspect supplied images and mounts. Explain automatic cleanup. Defer full manual teardown, orchestration and backup administration.",
  context = "Follow the [teaching links](#teaching-links) to see which parts of the [worked example](../../../topics/containers.md#worked-example) students use.",
  background = "Students have already applied a patch and deployed a revision to staging.",
  materials = "Supply one disposable application container with a transient hang, a healthy database with a known vote, a lookup and a mount patch.",
  help = "Each student operates their own instance with wiki syntax and TA help available.",
  instructions = "Record the original poll, voter and choice and PostgreSQL uptime before intervention.",
  support_notes = "Model [forced termination](https://docs.docker.com/reference/cli/docker/compose/kill/) only as an emergency fallback. The default signal leaves no opportunity for application cleanup.",
  assessment_notes = "These proposed prompts fit the [sampled practical checks](../../../assessment/assessment.md#frequency). Record the prediction before hints and note who chose the probe. A supplied command leaves independent probe selection untested. Neither prompt adds points or an individual passing requirement.",
  staff_tools = [r.tools.docker_compose, r.tools.curl, r.tools.lab_script],
  lecture = std.record.remove "activities" session & {
    activities = std.array.map
      (fun a => a & { outcomes = alignment."%{a.id}" })
      session.activities,
  },
  checks = [
    {
      id = "recovery-demo",
      items = [r.competencies.recover_service],
      software_need = "Show Bo’s successful retry alongside Ada’s original choice, service IDs and uptime before and after recovery.",
      tested_tools = [r.tools.docker_compose, r.tools.curl],
      kind = "Proposed demonstration",
      checkpoint = "recover",
      outcomes = ["W3-01"],
      guidance = "guided",
      evidence = "Show the retry and its response, identify the running services and compare database uptime and the original record.",
      limit = "Use the supplied probes. A successful save alone cannot establish continuity.",
    },
    {
      id = "mount-demo",
      software_need = "Compare the same fresh vote with records, spare and records reattached at /data after separate database replacements.",
      tested_tools = [r.tools.docker_compose],
      kind = "Proposed demonstration",
      checkpoint = "LAB-03/investigation-2/repair",
      outcomes = ["W3-02"],
      items = [r.concepts.named_volume, r.principles.replacement_reuses_mounted_data],
      guidance = "guided",
      evidence = "Given a replacement using a different empty volume at `/data`, predict which vote remains visible. Inspect the mount and explain the result using its source and destination.",
      limit = "Supply the inspection command. Record predictions before hints. A supplied inspection command cannot establish independent probe selection. An absent vote cannot establish deletion of the original volume.",
    },
  ],
} & (import "../../../../labs/lab-03/lab/plan.ncl")
