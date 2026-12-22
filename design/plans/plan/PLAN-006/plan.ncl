{
  key = "handler",
  status = "draft",
  title = "A valid vote change gets the wrong status",
  notes = "../topics/backend",
  swp = "Maintenance and architecture",
  requires = ["access"],
  level = "Apply",
  check = "Pause a second request, show its input and caller and identify the value that selected the branch. A passing test leaves debugger use unobserved.",
  limit = "Navigate supplied code and make a small change. Defer designing a new architecture and writing ADRs.",
  lecture = {
    minutes = 90,
    focus = "Separating the FastAPI handler and service makes a rule easier to test in isolation but adds a call to trace. Compare an inline rule.",
  },
  software_requirements = [
    "Expose the FastAPI handler, service branch and poll state for the same switch before and after closure. Supply staging events and resettable local tests so students can compare the HTTP status with the stored choice without implementing a client.",
  ],
  lab = {
    minutes = 180,
    routine = true,
    tasks = [
      [65, "Why does a valid vote change receive the wrong status? Match Ana’s switch to the HTTP handler. Inspect the input and caller at a local breakpoint, compare the service branch with its staging log, patch it and run unit and regression checks"],
      [35, "Can a small change reproduce a failure across two components? On a reset local copy introduce a defect that permits voting after closure. Choose a breakpoint, replay a switch after closure and inspect the caller and open flag. Revert, reset and verify rejection and an unchanged choice"],
    ],
  },
}
