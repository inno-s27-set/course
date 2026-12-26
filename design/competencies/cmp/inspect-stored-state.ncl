{
  id = "CMP:inspect-stored-state",
  key = "inspect-stored-state",
  title = "Inspect stored state for a specific case",
  status = "proposed",
  description = "The student can choose and inspect the stored data that would test a prediction about an application action.",
  rationale = "A maintainer needs to distinguish a lost update from a display problem before changing the storage code.",
  indicators = [
    {
      key = "select-record",
      action = "Choose a record that distinguishes outcomes",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Using the supplied schema and two candidate rows, explain which belongs to the vote change.",
          evidence = "The poll and voter identifiers and the alternatives they distinguish.",
        },
        intermediate = {
          performance = "For a changed vote sequence, choose a poll and voter and justify which possible stored choices separate predictions.",
          evidence = "A composite lookup key and competing row predictions.",
        },
        advanced = {
          performance = "When several records belong to the same voter, refine the selection and explain any ambiguity in identifying the current choice.",
          evidence = "Candidate keys, ordering evidence and any unresolved tie.",
        },
      },
    },
    {
      key = "compare-rows",
      action = "Compare stored state around an action",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Use a guided read-only lookup before and after a vote and explain the difference.",
          evidence = "Matching keys and both observed choices.",
        },
        intermediate = {
          performance = "For another poll, adapt the supplied read-only query and explain how the filter isolates the action.",
          evidence = "The revised filter and matched rows before and after the action.",
        },
        advanced = {
          performance = "When retries create multiple rows, adapt the read-only comparison and explain which changes can be attributed to one attempt.",
          evidence = "Ordered snapshots, attempt identifiers where available and any ambiguous writes.",
        },
      },
    },
    {
      key = "interpret-row",
      action = "Interpret storage evidence against a prediction",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Given two predictions, explain which one the observed row supports.",
          evidence = "The matching value and a statement of what the display could still show.",
        },
        intermediate = {
          performance = "For a new case, compare the row with predicted outcomes and justify the conclusion about persistence.",
          evidence = "Predicted and actual stored values and a separate unresolved question about display.",
        },
        advanced = {
          performance = "When a read may lag, contrast successive observations and explain what they establish about storage and display.",
          evidence = "Timed reads, supported predictions and limits on inferring what the user saw.",
        },
      },
    },
  ],
} | (import "../competency.ncl")
