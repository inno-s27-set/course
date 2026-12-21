# Full pilot reference assessment

[Lecture Polls](sw/SW-001.md) · Proposed scope · No runnable build

This unscheduled reference scope follows a changed vote through the browser, HTTP handler and SQL store.
It excludes registration and live updates. The supplied accounts hide provisioning.
To follow the trace in QR-001, students must already be able to [send a request](../operations/op/OP-012.md), [find a call in Python source](../operations/op/OP-007.md) and [run a read-only query](../operations/op/OP-001.md).
Review each proposed exercise separately and narrow the scope where possible.

## Capability assessment

**Missing — [CAP-001](../capabilities/cap/CAP-001.md).**
The [pilot specification](https://github.com/inno-s27-set/lecture-polls/blob/f9eedfdcff5dd70ed924a7c375bc11b76ab4686d/README.md) has no runnable application.
[QR-001](https://github.com/inno-s27-set/lecture-polls/blob/f9eedfdcff5dd70ed924a7c375bc11b76ab4686d/docs/quality-requirements/QR-001.md) proposes matching a changed vote to the same voter and poll.

For [a system students can understand](../constraints/con/CON-004.md), follow one vote from the browser to storage.
Use the poll and seeded voter as its key and the latest choice as its value.
On a working build, save a vote and repeat a supplied lookup before and after each intervention.
Check that the lookup reports a missing vote separately from an unavailable database.
A total alone could hide a different choice.

**Missing — [CAP-006](../capabilities/cap/CAP-006.md) and [CAP-009](../capabilities/cap/CAP-009.md).**
The same specification has no running API or request events for [EX-002](../exercises/ex/EX-002.md).
On a working build, select a read-only poll path, verify a known poll identifier and match two successive requests to distinct application events in the lab viewer.

**Missing — [CAP-011](../capabilities/cap/CAP-011.md).**
The pilot specification supplies no executable handler or ID propagation. Rehearse overlapping votes with response IDs and independently read back the committed choice. The isolated CAP-009 probe cannot verify this.

**Missing — [CAP-012](../capabilities/cap/CAP-012.md).**
No runnable build exposes an embedded ID in the pilot specification. Rehearse the stale build comparison on the assigned VM.

**Missing — [CAP-013](../capabilities/cap/CAP-013.md) vote fixture.**
The specification supplies no executable changed-vote test for the workflow. Supply contrasting runs before using [EX-004](../exercises/ex/EX-004.md).

**Missing — [CAP-014](../capabilities/cap/CAP-014.md).**
The specification has no executable voting rule or repair patch. Verify the proposed call boundary against the eventual source and supply a repeatable fixture.

**Missing — [CAP-015](../capabilities/cap/CAP-015.md).**
QR-001 proposes SQL access but supplies no schema, current-choice view or fixtures. Validate the query against a real build and check the second poll independently.

**Missing — [CAP-016](../capabilities/cap/CAP-016.md).**
The specification describes refresh and visibility after closure. It provides neither runnable pages nor response schemas. Verify the acknowledgement fields and results format before preparing captures.

**Missing — [CAP-017](../capabilities/cap/CAP-017.md).**
The poll rules specify owner-only management, but the pilot has no running sessions, close action or state lookup. Supply a resettable open poll and check both decision and resulting state.

**Missing — [CAP-018](../capabilities/cap/CAP-018.md).**
The pilot describes the change but has no executable variants or assertions. Verify the four outcomes against the same seed before using the exercise.

**Missing — [CAP-019](../capabilities/cap/CAP-019.md).**
No teacher results route, source layout or runnable trace is supplied. Confirm the proposed diagram against the implementation, including teacher access after closure and the point where the body is encoded.

**Missing — [CAP-020](../capabilities/cap/CAP-020.md).**
The pilot lacks an executable results endpoint, seeded workload and test. Verify the closed poll tally and check every response against it before evaluating timing.
