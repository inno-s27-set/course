let topics = (import "../../../wiki/registry.ncl").topics in
{
  key = "inspect-stored-state",
  title = "Inspect stored state for a specific case",
  status = "proposed",
  description = "The student can choose and inspect the stored data that would test a prediction about an application action.",
  rationale = "A maintainer needs to distinguish a lost update from a display problem before changing the storage code.",
  indicators-order = ["select-record", "compare-rows", "interpret-row", "join-records", "query-psql", "query-pgadmin"],
  indicators = {
    query-pgadmin = {
      action = "Run a read-only query in pgAdmin",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.database.tools.pgadmin],
          performance = "Execute a prepared statement in the pgAdmin Query Tool and locate the returned rows.",
          evidence = "Show the selected statement and its Data Output columns and values.",
        },
        intermediate = {
          tools = [topics.database.tools.pgadmin],
          performance = "Adapt a pgAdmin query for a different poll and check the selected database.",
          evidence = "Show the database connection, edited filter and matching output grid.",
        },
        advanced = {
          tools = [topics.database.tools.pgadmin],
          performance = "Investigate inconsistent results across pgAdmin Query Tool tabs.",
          evidence = "Compare connection and transaction state and rerun a controlled lookup in each tab.",
        },
      },
    },
    query-psql = {
      action = "Run a read-only query in psql",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.database.tools.psql],
          performance = "Run a prepared query at the psql prompt and capture its result.",
          evidence = "Show the executed statement and the returned columns and rows or empty result.",
        },
        intermediate = {
          tools = [topics.database.tools.psql],
          performance = "Adapt a lookup in psql for another voter while retaining the poll filter.",
          evidence = "Show the revised predicate and returned poll, voter and choice in the transcript.",
        },
        advanced = {
          tools = [topics.database.tools.psql],
          performance = "Investigate conflicting psql reads across transactions.",
          evidence = "Show connection details, transaction boundaries and repeated keyed queries that isolate a stale snapshot.",
        },
      },
    },
    select-record = {
      action = "Choose a record that distinguishes outcomes",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Using the supplied schema and two candidate rows, explain which belongs to the vote change.",
          evidence = "The poll and voter identifiers and the alternatives they distinguish.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed vote sequence, choose a poll and voter and justify which possible stored choices separate predictions.",
          evidence = "A composite lookup key and competing row predictions.",
        },
        advanced = {
          tools = [],
          performance = "When several records belong to the same voter, refine the selection and explain any ambiguity in identifying the current choice.",
          evidence = "Candidate keys, ordering evidence and any unresolved tie.",
        },
      },
    },
    compare-rows = {
      action = "Compare stored state around an action",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow the marked keys in the supplied rows before and after a vote and explain the difference.",
          evidence = "Matching keys and both observed choices.",
        },
        intermediate = {
          tools = [],
          performance = "For another poll, choose which rows to compare and explain how the keys isolate the action.",
          evidence = "The chosen keys and matched rows before and after the action.",
        },
        advanced = {
          tools = [],
          performance = "When retries create multiple rows, adapt the read-only comparison and explain which changes can be attributed to one attempt.",
          evidence = "Ordered snapshots, attempt identifiers where available and any ambiguous writes.",
        },
      },
    },
    interpret-row = {
      action = "Interpret storage evidence against a prediction",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given two predictions, explain which one the observed row supports.",
          evidence = "The matching value and a statement of what the display could still show.",
        },
        intermediate = {
          tools = [],
          performance = "For a new case, compare the row with predicted outcomes and justify the conclusion about persistence.",
          evidence = "Predicted and actual stored values and a separate unresolved question about display.",
        },
        advanced = {
          tools = [],
          performance = "When a read may lag, contrast successive observations and explain what they establish about storage and display.",
          evidence = "Timed reads, supported predictions and limits on inferring what the user saw.",
        },
      },
    },
    join-records = {
      action = "Join records on the intended keys and verify the number of matches per source record",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Apply the given join predicate to supplied rows and explain the match count for each source row.",
          evidence = "Show the predicate, original keys and matching right-hand IDs for each key.",
        },
        intermediate = {
          tools = [],
          performance = "Select the predicate for a changed population and justify the expected cardinality.",
          evidence = "Show the predicate and a per-key comparison that includes unmatched inputs.",
        },
        advanced = {
          tools = [],
          performance = "Investigate missing or repeated matches despite an unchanged total.",
          evidence = "Show unmatched keys, duplicate groups and a revised predicate, identifying any ambiguous associations the data cannot resolve.",
        },
      },
    },
  },
} | (import "../competency.ncl")
