{
  id = "CMP:run_known_revision",
  key = "run_known_revision",
  title = "Run a known revision",
  status = "proposed",
  expected_performance = "Given a prepared checkout and a requested revision, the student can establish which code is running and whether it is ready for a repeatable check.",
  rationale = "A teammate needs to know which version produced a result before trying to reproduce it.",
  observable_evidence = [
    "Choose the working directory and compare the checkout identifier with the requested revision.",
    "Start the application from that checkout, reset the fixture and run a relevant smoke test.",
    m%"
      Interpret the exit status and output.
      Report a mismatch even if the test passes.
    "%,
  ],
} | (import "../competency.ncl")
