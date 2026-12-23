let r = import "../../../../registry.ncl" in
let Lab = import "../../../../labs/lab.ncl" in
{
  id = "LAB-07",
  environment = "Local Lecture Polls with the two-voter seed and a read-only database account.",
  stack = [r.tools.fastapi, r.tools.postgresql],
  minutes = 180,
  routine_minutes = 80,
  investigations = [
    {
      id = "choices",
      title = "What changes after a second vote?",
      minutes = 45,
      schedule = [{ exercise = "EX-01", minutes = 45 }],
    },
    {
      id = "storage",
      title = "Which rows count?",
      minutes = 55,
      schedule = [{ exercise = "EX-03", minutes = 55 }],
    },
  ],
} | Lab
