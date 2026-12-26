{
  id = "CMP:run_known_revision",
  key = "run_known_revision",
  title = "Run a known revision",
  status = "proposed",
  expected_performance = "Given a prepared checkout and a requested revision, the student can establish which code is running and whether it is ready for a repeatable check.",
  observable_evidence = [
    "Choose the working directory and compare the checkout identifier with the requested revision.",
    "Start the application from that checkout, reset the fixture and run a relevant smoke test.",
    m%"
      Interpret the exit status and output.
      Report a mismatch even if the test passes.
    "%,
  ],
  lab_practice = "Run the vote-counting test from a clean checkout, then repeat with two similarly named checkouts.",
  exam = {
    coverage = "Not required",
    summary = "Choosing the right checkout",
    individual_evidence = m%"
      Show the selected path, revision, command and result.
      Explain whether the run can be used to investigate the report.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam supplies the starting repository.
      A successful replay gives little evidence of choosing between checkouts.
    "%,
  },
  dependencies = "None within SET.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a prepared environment, revision identifier, run and reset instructions and a shell reference.
  "%,
  rationale = "A teammate needs to know which version produced a result before trying to reproduce it.",
} | (import "../competency.ncl")
