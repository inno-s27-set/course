"""Nickel sources for a temporary course with one scheduled exercise."""

PLAN = """{
  candidates = ["EX@LAB-01//EX-99"],
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
}
"""

LAB = """{
  intro = "Which replay agrees with the votes?",
  minutes = 180,
  routine-minutes = 80,
  environment = "Local replay",
  stack = ["TOOL@TOPIC:python//python-interpreter"],
  exercises = { EX-01 = import "exercises/exercise-01/exercise.ncl" },
}
"""

EX = """let r = import "../../../../../design/registry.ncl" in
let contracts = import "../../../../../design/contracts.ncl" in
{
  minutes = 100,
  student = { title = "Compare", sections = [{ heading = "Run", text = "Compare." }] },
  requires = [],
  instructor = { evidence = ["Report the verdict."] },
  capabilities = {
    inputs = "Supply two independent replay inputs.",
    replay = "Run each candidate on a fresh pair.",
  },
  checkpoint = {
    checks-order = ["prediction", "verdict"],
    checks = {
      prediction = {
        prompt = "What did you predict?",
        kind = 'WrittenResponse,
        guidance = "unknown",
        operations-order = ["report"],
        operations.report = { requires = {}, assesses = { competencies = [r.competencies.evaluate-repairs] }, action = "Write the answer.", result = "The answer names the candidate." },
        expected = "Prediction",
        limitations = "On paper",
      },
      verdict = {
        prompt = "Which candidate passed?",
        kind = 'WrittenResponse,
        guidance = "unknown",
        operations-order = ["report"],
        operations.report = { requires = {}, assesses = { competencies = [r.competencies.evaluate-repairs] }, action = "Write the answer.", result = "The answer names the candidate." },
        expected = "Counts",
        limitations = "One input",
      },
    },
  },
  activities-order = ["run", "judge"],
  activities = {
    run = {
      minutes = 70,
      task = "Run the two candidates.",
      support = "Show the runner.",
      operations-order = ["run-both"],
      operations.run-both = {action = "Run both.", result = "Two counts.", role = "guided", requires = {}, practises = {}, tools.supporting = [r.tools.python-interpreter]},
    },
    judge = {
      minutes = 30,
      requires = ["run"],
      task = "Give each verdict.",
      support = "Ask about totals.",
      operations-order = ["compare-counts"],
      operations.compare-counts = {action = "Compare counts.", result = "A verdict.", role = "guided", requires = {}, practises = {}, tools.supporting = []},
    },
  },
}
"""
