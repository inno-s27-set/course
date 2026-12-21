# Full pilot reference assessment

[Lecture Polls](../course-decisions/cdr/CDR-002.md#teaching-project) · Proposed scope · No runnable build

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

## Environment checks

These checks cover the student setup for proposed exercises. Record results in the weekly variant when an exercise is scheduled.

### Release comparison

**Unverified — [CAP-012](../capabilities/cap/CAP-012.md).**
On the assigned VM, advance the checkout to the binding patch and probe the running build over loopback.
It should still report the original revision until redeployment, then report the patched commit.
The [submission check](../assessment/assessment.md#matching-a-deployment-to-a-submission) requires redeployment for configuration changes.

**Unverified — [CAP-013](../capabilities/cap/CAP-013.md).**
VM smoke tests leave workflow access untested. Use a student fork and verify read access to both run logs, including exact test selection and revisions.

### Local debugging

**Unverified — [CAP-014](../capabilities/cap/CAP-014.md).**
On a student laptop, launch one worker without reload and confirm that a browser request pauses in that process. Inspect the stack and result, resume and verify that the browser receives the response.

### Database access

**Unverified — [CAP-015](../capabilities/cap/CAP-015.md).**
With student permissions, open the practice data in pgAdmin and run the filtered query. Check the database identity and refresh after a separate writer commits.

### Browser investigation

**Unverified — [CAP-016](../capabilities/cap/CAP-016.md).**
On a student laptop, keep the owner and voter signed in separately for [EX-007](../exercises/ex/EX-007.md).
Use the voter’s Network panel to read the vote acknowledgement and, after the owner closes voting, match a fresh results response to the poll on the refreshed page.

### Account separation

**Unverified — [CAP-017](../capabilities/cap/CAP-017.md).**
On a student laptop, rehearse with isolated browser profiles for the two teachers and voter. Verify each active identity after switching profiles and reset the fixture before repeating.

### Test execution

**Unverified — [CAP-018](../capabilities/cap/CAP-018.md).**
On a student laptop run both named cases in either order. Confirm fixture reset, revision and test selection, and distinguish a failed assertion from a setup error.

### Results trace

**Unverified — [CAP-019](../capabilities/cap/CAP-019.md).**
On a student laptop, disable automatic retries and trace one owner request for [poll 17](../topics/architecture.md#worked-example) per run.
Use the [local debugger](#local-debugging) to show the handler frame, service arguments, branch taken for each choice and returned counts.
Inspect the encoded body, resume before timeout and match the fresh HTTP response to the settled page.
Start with a correct build, restore the same closed poll and repeat at the same breakpoints with only the supplied response mapping defect enabled.
Both runs must return Ana B and Ben A from the repository and A = 1, B = 1 from the service.
Verify that the encoded body, HTTP response and page all change from A = 1, B = 1 to A = 2, B = 0.

### Timed results

**Unverified — [CAP-020](../capabilities/cap/CAP-020.md).**
Rehearse with a separate client and the assigned VM. Verify ten sessions, actual start spacing, warm-up exclusion and all 1,000 outcomes including timeouts. Confirm the client measures through body receipt and can keep pace under delays.
