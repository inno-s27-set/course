let r = import "../../../../registry.ncl" in
let Lab = import "../../../../labs/lab.ncl" in
{
  id = "LAB-07",
  environment = "Local Lecture Polls with the two-voter seed and a read-only database account.",
  stack = [r.tools.fastapi, r.tools.postgresql],
  minutes = 180,
  routine_minutes = 80,
  outcomes = [{
    id = "baseline",
    level = "Understand",
    requires = [],
    targets = [r.competencies.trace_behavior],
    action = "Describe the initial poll.",
    criterion = "Name the two voters and their choices.",
    limit = "The page alone cannot establish how votes are stored.",
    rationale = "The pair needs a common starting state.",
  }],
  investigations = [
    {
      id = "choices",
      title = "What changes after a second vote?",
      minutes = 45,
      schedule = [
        {
          id = "orient",
          operations = [
            {
              action = "Read the starting poll aloud.",
              result = "The group identifies the seeded poll.",
              role = "guided",
              tools = [],
            },
          ],
          minutes = 5,
          task = "Read the seeded poll aloud.",
          support = "Display the starting page.",
          outcomes = ["baseline"],
        },
        { exercise = "EX-01", minutes = 40 },
      ],
    },
    {
      id = "storage",
      title = "Which rows count?",
      minutes = 55,
      schedule = [{ exercise = "EX-03", minutes = 55 }],
    },
  ],
} | Lab
