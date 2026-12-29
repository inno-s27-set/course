# Hypothetical storage exercise and two prompts with different evidence.
let c = import "../../contracts.ncl" in
let r = import "../../registry.ncl" in
let volume = r.concepts.named-volume in
let reuse = r.principles.replacement-reuses-mounted-data in
let restart = r.principles.restart-preserves-writable-layer in
let basic = r.competencies.diagnose-discrepancy.indicators.explain-mechanism.levels.basic in
{
  activity =
    {
      id = "compare-mounts",
      actor = "student",
      minutes = 10,
      task = "Compare a restart with a replacement using an empty volume.",
      support = "Supply the inspection command and the rule for mounted data.",
      operations-order = ["inspect", "predict"],
      operations = {
        inspect = {
          role = "guided",
          action = "Run the supplied inspection command.",
          result = "The mount list appears.",
          requires = {},
          practises = {},
          tools.environment = [r.tools.docker],
          support = "Copy the supplied command verbatim.",
        },
        predict = {
          role = "guided",
          action = "State the restart rule, identify the volume and explain your prediction for a different volume.",
          result = "The old votes remain on the original volume.",
          requires = { principles = [restart] },
          introduces = { concepts = [volume] },
          practises = {
            principles = [
              reuse
            ],
            levels = [
              basic
            ]
          },
          knowledge = [{ item = reuse, actions = ["apply", "explain"] }],
          changed-case = true,
        },
      },
    } | c.activity,
  checkpoint =
    {
      scope = "LAB-03//EX-01",
      checks-order = ["predict-only", "explain-result"],
      checks = {
        predict-only = {
          kind = 'WrittenResponse,
          prompt = "Which votes will appear with another empty volume?",
          expected = "No old votes appear.",
          limitations = "The prediction leaves recall and explanation open.",
          ta-instructions = "Print the rule and identify the new volume.",
          guidance = "guided",
          operations-order = ["predict"],
          operations.predict = {
            action = "Apply the mount rule to the empty volume.",
            result = "No votes are present.",
            requires = {},
            assesses = { principles = [reuse] },
            knowledge = [{ item = reuse, actions = ["apply"] }],
          },
        },
        explain-result = {
          kind = 'OralExplanation,
          prompt = "Explain why the votes disappeared using the highlighted mount.",
          expected = "The original volume still contains the votes.",
          limitations = "The prompt supplies the observation.",
          guidance = "guided",
          operations-order = ["explain"],
          operations.explain = {
            action = "Identify the volume and explain the change.",
            result = "The replacement uses a different volume.",
            knowledge = [
              { item = reuse, actions = ["explain"] },
              { item = volume, actions = ["recognize"] },
            ],
            requires = {},
            assesses = { principles = [reuse], concepts = [volume], levels = [basic] },
          },
        },
      },
    } | c.checkpoint,
}
