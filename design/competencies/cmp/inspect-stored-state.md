<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/inspect-stored-state.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:inspect-stored-state · Inspect stored state for a specific case

## Description

The student can choose and inspect the stored data that would test a prediction about an application action.

## Why it matters

A maintainer needs to distinguish a lost update from a display problem before changing the storage code.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Choose a record that distinguishes outcomes (`select-record`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Using the supplied schema and two candidate rows, explain which belongs to the vote change.
  **Evidence.**
  The poll and voter identifiers and the alternatives they distinguish.
  **Tools.** None
- **Intermediate.**
  For a changed vote sequence, choose a poll and voter and justify which possible stored choices separate predictions.
  **Evidence.**
  A composite lookup key and competing row predictions.
  **Tools.** None
- **Advanced.**
  When several records belong to the same voter, refine the selection and explain any ambiguity in identifying the current choice.
  **Evidence.**
  Candidate keys, ordering evidence and any unresolved tie.
  **Tools.** None

### Compare stored state around an action (`compare-rows`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the marked keys in the supplied rows before and after a vote and explain the difference.
  **Evidence.**
  Matching keys and both observed choices.
  **Tools.** None
- **Intermediate.**
  For another poll, choose which rows to compare and explain how the keys isolate the action.
  **Evidence.**
  The chosen keys and matched rows before and after the action.
  **Tools.** None
- **Advanced.**
  When retries create multiple rows, adapt the read-only comparison and explain which changes can be attributed to one attempt.
  **Evidence.**
  Ordered snapshots, attempt identifiers where available and any ambiguous writes.
  **Tools.** None

### Interpret storage evidence against a prediction (`interpret-row`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given two predictions, explain which one the observed row supports.
  **Evidence.**
  The matching value and a statement of what the display could still show.
  **Tools.** None
- **Intermediate.**
  For a new case, compare the row with predicted outcomes and justify the conclusion about persistence.
  **Evidence.**
  Predicted and actual stored values and a separate unresolved question about display.
  **Tools.** None
- **Advanced.**
  When a read may lag, contrast successive observations and explain what they establish about storage and display.
  **Evidence.**
  Timed reads, supported predictions and limits on inferring what the user saw.
  **Tools.** None

### Join records on the intended keys and verify the number of matches per source record (`join-records`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Apply the given join predicate to supplied rows and explain the match count for each source row.
  **Evidence.**
  Show the predicate, original keys and matching right-hand IDs for each key.
  **Tools.** None
- **Intermediate.**
  Select the predicate for a changed population and justify the expected cardinality.
  **Evidence.**
  Show the predicate and a per-key comparison that includes unmatched inputs.
  **Tools.** None
- **Advanced.**
  Investigate missing or repeated matches despite an unchanged total.
  **Evidence.**
  Show unmatched keys, duplicate groups and a revised predicate, identifying any ambiguous associations the data cannot resolve.
  **Tools.** None

### Run a read-only query in psql (`query-psql`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Run a prepared query at the psql prompt and capture its result.
  **Evidence.**
  Show the executed statement and the returned columns and rows or empty result.
  **Tools.** `TOOL@TOPIC:database//psql`
- **Intermediate.**
  Adapt a lookup in psql for another voter while retaining the poll filter.
  **Evidence.**
  Show the revised predicate and returned poll, voter and choice in the transcript.
  **Tools.** `TOOL@TOPIC:database//psql`
- **Advanced.**
  Investigate conflicting psql reads across transactions.
  **Evidence.**
  Show connection details, transaction boundaries and repeated keyed queries that isolate a stale snapshot.
  **Tools.** `TOOL@TOPIC:database//psql`

### Run a read-only query in pgAdmin (`query-pgadmin`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Execute a prepared statement in the pgAdmin Query Tool and locate the returned rows.
  **Evidence.**
  Show the selected statement and its Data Output columns and values.
  **Tools.** `TOOL@TOPIC:database//pgadmin`
- **Intermediate.**
  Adapt a pgAdmin query for a different poll and check the selected database.
  **Evidence.**
  Show the database connection, edited filter and matching output grid.
  **Tools.** `TOOL@TOPIC:database//pgadmin`
- **Advanced.**
  Investigate inconsistent results across pgAdmin Query Tool tabs.
  **Evidence.**
  Compare connection and transaction state and rerun a controlled lookup in each tab.
  **Tools.** `TOOL@TOPIC:database//pgadmin`
