"""Nickel sources for a temporary course with one scheduled exercise."""

PLAN = """{
  title = "Pilot",
  question = "Which input would distinguish the repairs?",
  candidates = ["EX@LAB-01//EX-99"],
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
  outcomes = [
    {
      id = "OUT-01",
      level = "Evaluate",
      requires = [],
      action = "Compare.",
      criterion = "Use counts.",
      limit = "One poll.",
      targets = ["CMP:evaluate_repairs"],
      rationale = "A worked case supplies the choice.",
    },
  ],
}
"""

LAB = """{
  id = "LAB-01",
  minutes = 180,
  routine_minutes = 80,
  environment = "Local replay",
  stack = ["TOOL@TOPIC:python//python_interpreter"],
  exercises = { "EX-01" = import "exercises/exercise-01/exercise.ncl" },
}
"""

EX = """{
  minutes = 100,
  id = "EX-01",
  student = { title = "Compare", sections = [{ heading = "Run", text = "Compare." }] },
  requires = [],
  instructor = { evidence = ["Report the verdict."] },
  capabilities = {
    replay = "Run each candidate on a fresh pair.",
  },
  checks = [
    {
      id = "prediction",
      checkpoint = "run",
      outcomes = ["OUT-01"],
      kind = "Sample",
      evidence = "Prediction",
      limit = "On paper",
      no_software = "Read the prediction.",
    },
    {
      id = "verdict",
      checkpoint = "judge",
      outcomes = ["OUT-01"],
      kind = "Sample",
      evidence = "Counts",
      limit = "One input",
      software_need = "Supply two independent replay inputs.",
    },
  ],
  activities = [
    {
      id = "run",
      minutes = 70,
      task = "Run the two candidates.",
      support = "Show the runner.",
      outcomes = ["OUT-01"],
      operations = [{id = "run-both", action = "Run both.", result = "Two counts.", role = "guided", tools = ["TOOL@TOPIC:python//python_interpreter"]}],
    },
    {
      id = "judge",
      minutes = 30,
      requires = ["run"],
      task = "Give each verdict.",
      support = "Ask about totals.",
      outcomes = ["OUT-01"],
      operations = [{id = "compare-counts", action = "Compare counts.", result = "A verdict.", role = "guided", tools = []}],
    },
  ],
}
"""
