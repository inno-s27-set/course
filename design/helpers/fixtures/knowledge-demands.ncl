# Hypothetical storage exercise and two prompts with different evidence.
let c = import "../../contracts.ncl" in
let r = import "../../registry.ncl" in
let volume = r.concepts.named-volume in
let reuse = r.principles.replacement-reuses-mounted-data in
let restart = r.principles.restart-preserves-writable-layer in
let basic = r.competencies.diagnose-discrepancy.indicators.explain-mechanism.levels.basic in
{
  activity = {
    id = "compare-mounts",
    actor = "student",
    minutes = 10,
    task = "Compare a restart with a replacement using an empty volume.",
    support = "Supply the inspection command and the rule for mounted data.",
    operations = [
      {
        id = "inspect",
        role = "guided",
        action = "Run the supplied inspection command.",
        result = "The mount list appears.",
        tools = [r.tools.docker],
        support = "Copy the supplied command verbatim.",
      },
      {
        id = "predict",
        role = "guided",
        action = "State the restart rule, identify the volume and explain your prediction for a different volume.",
        result = "The old votes remain on the original volume.",
        requires = [restart],
        introduces = [volume],
        practises = [reuse, basic],
        knowledge = {
          "%{restart.id}" = ["recall"],
          "%{volume.id}" = ["recognize"],
          "%{reuse.id}" = ["apply", "explain"],
        },
        changed-case = true,
      },
    ],
  } | c.activity,
  checks = [
    {
      id = "predict-only",
      kind = "Written prediction",
      evidence = "Which votes will appear with another empty volume?",
      limit = "The prediction leaves recall and explanation open.",
      support = "Print the rule and identify the new volume.",
      guidance = "guided",
      changed-case = true,
      items = [reuse],
      knowledge."%{reuse.id}" = ["apply"],
      assesses = [],
    },
    {
      id = "explain-result",
      kind = "Oral explanation",
      evidence = "Explain why the votes disappeared using the highlighted mount.",
      limit = "The prompt supplies the observation.",
      guidance = "guided",
      items = [reuse, volume],
      knowledge."%{reuse.id}" = ["explain"],
      assesses = [basic],
    },
  ] | Array c.check,
}
