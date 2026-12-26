{
  id = "PP:setup_delays",
  key = "setup_delays",
  title = "Setup took too long",
  status = "reported",
  context = "Previous SET",
  observation = "In the previous SET iteration, students spent too long installing software, starting it and connecting to services.",
  impact = m%"
    Setup delayed readiness.
    We lack setup timings and records of missed activities, so the effect on practice time is unknown.
  "%,
  proposed_solutions = "Offer a short setup path for each lab alongside full instructions.",
} | (import "../pain_point.ncl")
