{
  id = "RISK:laptop_differences",
  key = "laptop_differences",
  title = "Laptop differences consume investigation time",
  status = "open",
  iteration = "S27",
  owner = "Lab infrastructure lead",
  likelihood = "high",
  impact = "high",
  event = "With different host runtimes and file systems, a working lab may fail or run slowly on some laptops, leaving students unable to finish verification.",
  likelihood_reason = m%"
    [PP:setup_delays](../../pain-points/pp/setup_delays.md), [PP:node_requires_nix](../../pain-points/pp/node_requires_nix.md) and [PP:wsl_performance](../../pain-points/pp/wsl_performance.md) describe multiple setup problems.
    Neither Node.js nor WSL is established as the cause in S27.
  "%,
  impact_reason = "Repeated losses on the machines in [CON:personal_laptops](../../constraints/con/personal_laptops.md) can remove whole practice opportunities under [CON:investigation_time](../../constraints/con/investigation_time.md) and threaten [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).",
  review_trigger = m%"
    Review during setup and labs 2–9.
    Flag a failed smoke test or a start, reset or interruption that leaves less than 100 investigation minutes.
  "%,
  prevention = "Use the planned lab 1 recovery time to test a short launch path and a documented reset on each supported system.",
  contingency = "Move affected students to a verified environment and arrange replacement practice for missed steps.",
  verification = m%"
    Time first and repeated runs on Windows with WSL, Linux and macOS.
    Compare usable minutes and unfinished cases by configuration, including non-starters.
  "%,
  remaining_exposure = "The setup allowance cannot absorb every later fork or hardware difference.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-90.
  "%,
} | (import "../risk.ncl")
