{
  id = "PP:slow_marking",
  key = "slow_marking",
  title = "Marking the written final took too long",
  status = "reported",
  context = "Previous SET",
  observation = "In the previous SET iteration, graders had to mark a written final exam.",
  impact = m%"
    Graders spent too long marking the exam.
    Neither hours per script nor a delay in returning marks is documented.
  "%,
  proposed_solutions = "Drop handwritten tests and use multiple-choice lab tests with a shared question bank shuffled for each student.",
} | (import "../pain_point.ncl")
