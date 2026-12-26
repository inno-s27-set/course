{
  id = "PP:slow_marking",
  key = "slow_marking",
  title = "Marking the written final took too long",
  status = "reported",
  context = "Previous SET",
  observation = "In the previous SET iteration, graders had to mark a written final exam.",
  impact = m%"
    Marking took too long according to the retrospective.
    Neither hours per script nor a delay in returning marks is documented.
  "%,
  proposed_solutions = "Drop handwritten tests and use multiple-choice lab tests with a shared question bank shuffled for each student.",
  source = m%"
    [Retrospective](../README.md#source-and-scope), entry 15 at line 536, reviewed 2026-12-21.
    The event date and prevalence are unknown.
  "%,
} | (import "../pain_point.ncl")
