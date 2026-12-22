{
  key = "quality",
  status = "draft",
  title = "CI passes while a changed vote counts for the wrong choice",
  notes = "../topics/testing",
  swp = "Release acceptance",
  requires = ["revision", "count"],
  level = "Evaluate",
  check = "For a passing CI run, select the strongest claim supported by the executed checks and name a concrete untested case.",
  limit = "Run and critique supplied tests. Defer building a test suite and designing CI from scratch.",
  lecture = {
    minutes = 90,
    focus = "A unit check gives quick feedback on the rule. A slower browser check also exercises integration and rendering. Compare which failures each could reveal.",
  },
  software_requirements = [
    "Run a total-only check and a per-choice assertion against repeatable switches in both directions. Include the workflow, browser replay through closure, staging events and two candidate repairs. Supply the fixtures so students can focus on what each check detects.",
  ],
  lab = {
    minutes = 180,
    routine = true,
    tasks = [
      [30, "What did the green run check? Match the requirement to workflow steps and static check reports and verify why a total-only test accepts A=2, B=0 instead of 1/1"],
      [70, "Would the workflow catch the failure? Adapt the Python assertion to check both choices. Replay the switch through closure, match the failure to staging logs and verify the corrected workflow catches it. Compare two supplied Python repairs on fresh fixtures with both switch directions and explain which to keep"],
    ],
  },
}
