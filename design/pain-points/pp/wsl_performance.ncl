{
  id = "PP:wsl_performance",
  key = "wsl_performance",
  title = "Some programs ran slowly under WSL",
  status = "reported",
  context = "Previous SET",
  observation = "In the previous SET iteration, some programs ran slowly for users of Windows Subsystem for Linux (WSL).",
  impact = m%"
    The report gives no program names, timings, comparison machines or missed work.
    It does not isolate WSL as the cause.
  "%,
  proposed_solutions = "Encourage dual booting with Linux.",
  source = m%"
    [Retrospective](../README.md#source-and-scope), entry 17 at line 559, reviewed 2026-12-21.
    The event date and prevalence are unknown.
  "%,
} | (import "../pain_point.ncl")
