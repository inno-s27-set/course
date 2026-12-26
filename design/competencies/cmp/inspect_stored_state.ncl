{
  id = "CMP:inspect_stored_state",
  key = "inspect_stored_state",
  title = "Inspect stored state for a specific case",
  status = "proposed",
  expected_performance = "The student can choose and inspect the stored data that would test a prediction about an application action.",
  rationale = "A maintainer needs to distinguish a lost update from a display problem before changing the storage code.",
  observable_evidence = [
    "Identify the poll and voter that distinguish the competing outcomes.",
    "Adapt a supplied read-only query and compare the matching row before and after the action.",
    "Explain which prediction the row supports and what remains unknown about the displayed result.",
  ],
} | (import "../competency.ncl")
