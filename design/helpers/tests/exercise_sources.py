"""Nickel sources for a temporary course with one scheduled exercise."""

PLAN = """{
  title = "Pilot",
  question = "Which input would distinguish the repairs?",
  candidates = ["EX@LAB-01//EX-99"],
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
  outcomes = [
    {
      id = "OUT:compare",
      level = "Evaluate",
      requires = [],
      action = "Compare.",
      criterion = "Use counts.",
      limit = "One poll.",
      targets = ["LVL@CMP:evaluate-repairs//compare-runs/basic"],
      rationale = "A worked case supplies the choice.",
    },
  ],
}
"""

LAB = """{
  id = "LAB-01",
  minutes = 180,
  routine-minutes = 80,
  environment = "Local replay",
  stack = ["TOOL@TOPIC:python//python-interpreter"],
  exercises = { "EX-01" = import "exercises/exercise-01/exercise.ncl" },
}
"""

EX = """let contracts = import "../../../../../design/contracts.ncl" in
{
  minutes = 100,
  student = { title = "Compare", sections = [{ heading = "Run", text = "Compare." }] },
  requires = [],
  instructor = { evidence = ["Report the verdict."] },
  capabilities = {
    replay = "Run each candidate on a fresh pair.",
  },
  checks = contracts.ordered check-order check-by-id,
  check-order | not_exported = ["prediction", "verdict"],
  check-by-id | not_exported | contracts.check-definitions = {
    prediction = {
      checkpoint = "run",
      outcomes = ["OUT:compare"],
      kind = "Sample",
      evidence = "Prediction",
      limit = "On paper",
      no-software = "Read the prediction.",
    },
    verdict = {
      checkpoint = "judge",
      outcomes = ["OUT:compare"],
      kind = "Sample",
      evidence = "Counts",
      limit = "One input",
      software-need = "Supply two independent replay inputs.",
    },
  },
  activities = [
    {
      id = "run",
      minutes = 70,
      task = "Run the two candidates.",
      support = "Show the runner.",
      outcomes = ["OUT:compare"],
      operations = [{id = "run-both", action = "Run both.", result = "Two counts.", role = "guided", tools = ["TOOL@TOPIC:python//python-interpreter"]}],
    },
    {
      id = "judge",
      minutes = 30,
      requires = ["run"],
      task = "Give each verdict.",
      support = "Ask about totals.",
      outcomes = ["OUT:compare"],
      operations = [{id = "compare-counts", action = "Compare counts.", result = "A verdict.", role = "guided", tools = []}],
    },
  ],
}
"""
