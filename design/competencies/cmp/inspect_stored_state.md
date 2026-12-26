<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/inspect_stored_state.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:inspect_stored_state · Inspect stored state for a specific case

## Expected performance

The student can choose and inspect the stored data that would test a prediction about an application action.

## Observable evidence

- Identify the poll and voter that distinguish the competing outcomes.
- Adapt a supplied read-only query and compare the matching row before and after the action.
- Explain which prediction the row supports and what remains unknown about the displayed result.

## Practice and individual evidence

- **Lab practice.**
  Change the poll and voter filters to follow Ana’s switch while Ben’s vote stays fixed.
- **Possible individual demonstration.**
  For a different voter, show the query and both observations.
  Explain why inspecting an unchanged voter cannot establish whether the switch persisted.
- **Passing minimum.**
  None proposed for this target.
  The exam allows students to choose a different boundary or tool.
  A correct diagnosis can leave SQL use unobserved.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a seeded database, schema, read-only access and a working lookup for another case.

## Why it matters

A maintainer needs to distinguish a lost update from a display problem before changing the storage code.
