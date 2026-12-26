{
  id = "PP:setup_delays",
  key = "setup_delays",
  title = "Setup took too long",
  status = "reported",
  context = "Previous SET",
  observation = "In the previous SET iteration, students spent too long installing software, starting it and connecting to services.",
  impact = m%"
    Setup delayed readiness.
    Less time for practice is plausible, but the account gives neither timings nor missed activities.
  "%,
  proposed_solutions = "Offer a short setup path for each lab alongside full instructions.",
  source = m%"
    [Retrospective](../README.md#source-and-scope), entry 01 at line 415, reviewed 2026-12-21.
    The event date and prevalence are unknown.
  "%,
} | (import "../pain_point.ncl")
