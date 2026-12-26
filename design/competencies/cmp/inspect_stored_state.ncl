{
  id = "CMP:inspect_stored_state",
  key = "inspect_stored_state",
  title = "Inspect stored state for a specific case",
  status = "proposed",
  expected_performance = "The student can choose and inspect the stored data that would test a prediction about an application action.",
  observable_evidence = [
    "Identify the poll and voter that distinguish the competing outcomes.",
    "Adapt a supplied read-only query and compare the matching row before and after the action.",
    "Explain which prediction the row supports and what remains unknown about the displayed result.",
  ],
  lab_practice = "Change the poll and voter filters to follow Ana’s switch while Ben’s vote stays fixed.",
  exam = {
    coverage = "Not required",
    summary = "Selecting and interpreting a stored row",
    individual_evidence = m%"
      For a different voter, show the query and both observations.
      Explain why inspecting an unchanged voter cannot establish whether the switch persisted.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam allows students to choose a different boundary or tool.
      A correct diagnosis can leave SQL use unobserved.
    "%,
  },
  dependencies = "None within SET.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a seeded database, schema, read-only access and a working lookup for another case.
  "%,
  rationale = "A maintainer needs to distinguish a lost update from a display problem before changing the storage code.",
} | (import "../competency.ncl")
