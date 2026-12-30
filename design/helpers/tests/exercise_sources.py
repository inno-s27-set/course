"""Nickel sources for a temporary course with one scheduled exercise."""

PLAN = """{
  candidates = ["EX@LAB-01//EX-99"],
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
}
"""

LAB = """{
  intro = "Which replay agrees with the votes?",
  minutes = 180,
  exercises = { EX-01 = import "exercises/exercise-01/exercise.ncl" },
}
"""

EX = """let r = import "../../../../../design/registry.ncl" in
let contracts = import "../../../../../design/contracts.ncl" in
{
  minutes = 100,
  student = { title = "Compare", sections = [{ heading = "Run", text = "Compare." }] },
  checkpoint = {
    checks-order = ["prediction", "verdict"],
    checks = {
      prediction = {
        prompt = "What will each highlighted edit return for the reported case?",
        kind = 'WrittenResponse,
        guidance = "unknown",
        operations-order = ["report"],
        operations.report = { requires = {}, assesses = { levels = [r.competencies.evaluate-repairs.indicators.predict-patches.levels.basic] }, action = "Trace each edit.", result = "Each prediction identifies the operation that determines the result." },
        expected = "One justified prediction for each edit.",
        limitations = "On paper",
      },
      verdict = {
        prompt = "How did you ensure that both candidates ran under the same conditions?",
        kind = 'WrittenResponse,
        guidance = "unknown",
        operations-order = ["report"],
        operations.report = { requires = {}, assesses = { levels = [r.competencies.evaluate-repairs.indicators.compare-runs.levels.basic] }, action = "Show the initial state and result of each run and explain the reset.", result = "Both runs used the same initial state and input." },
        expected = "Two separate results and the reason for resetting between runs.",
        limitations = "One input",
      },
    },
  },
  activities-order = ["run", "judge"],
  activities = {
    run = {
      minutes = 70,
      task = "Run the two candidates.",
      operations-order = ["run-both"],
      operations.run-both = {action = "Reset before each run and explain why.", result = "Two counts from the same initial state and input.", role = "guided", requires = {}, practises.levels = [r.competencies.evaluate-repairs.indicators.compare-runs.levels.basic]},
    },
    judge = {
      minutes = 30,
      requires = ["run"],
      task = "Give each verdict.",
      operations-order = ["compare-counts"],
      operations.compare-counts = {action = "Compare counts.", result = "A verdict.", role = "guided", requires = {}, practises = {}},
    },
  },
}
"""
