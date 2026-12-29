# Full pilot reference assessment

[Lecture Polls](../course-decisions/cdr/evaluate-lecture-polls.md#teaching-project) · Full application proposal · No runnable build at the assessed revision

The findings below apply to the linked specification revision.
See the [Week 7 pilot decisions](../curriculum/week-7.md) for the working trace, isolated replays and remaining gaps in the pinned lab.

This unscheduled reference scope follows a changed vote through the browser, HTTP handler and SQL store.
It excludes registration and live updates.
The supplied accounts hide provisioning.
To follow the trace in QR-001, students must already be able to send a request, find a call in Python source and run a read-only query.
Review each proposed exercise separately and narrow the scope where possible.

## Capability assessment

**Missing — save and retrieve an identifiable record.**
The [pilot specification](https://github.com/inno-s27-set/lecture-polls/blob/f9eedfdcff5dd70ed924a7c375bc11b76ab4686d/README.md) has no runnable application.
[QR-001](https://github.com/inno-s27-set/lecture-polls/blob/f9eedfdcff5dd70ed924a7c375bc11b76ab4686d/docs/quality-requirements/QR-001.md) proposes matching a changed vote to the same voter and poll.

For [a system students can understand](../constraints/con/system-complexity.md), follow one vote from the browser to storage.
Use the poll and seeded voter as its key and the latest choice as its value.
On a working build, save a vote and repeat a supplied lookup before and after each intervention.
Check that the lookup reports a missing vote separately from an unavailable database.
A total alone could hide a different choice.
[TASK-259](../../backlog/tasks/task-259%20-%20Explain-Lab-3-vote-persistence-across-container-replacement.md) tracks the keyed lookup, failure control and container replacement procedure for Lab 03.

**Missing — serve a recognizable application response and match a request to an application event.**
The same specification has no running API or request events for [the staging investigation](../plans/plan/PLAN-04/brief.md#exlab-04ex-02).
On a working build, select a read-only poll path, verify a known poll identifier and match two successive requests to distinct application events in the lab viewer.
[TASK-119](../../backlog/tasks/task-119%20-%20Locate-the-Lab-4-reachability-failure-from-laptop-and-VM.md) tracks the API, build identifier and network rehearsal for Lab 04.

**Missing — distinguish concurrent requests by identifier.**
The pilot specification supplies no executable handler or ID propagation.
Rehearse overlapping votes with response IDs and independently read back the committed choice.
An isolated request matched by time and path cannot verify this.

**Missing — identify the running build independently of the checkout.**
No runnable build exposes an embedded ID in the pilot specification.
Rehearse the stale build comparison on the assigned VM.

**Missing — inspect revision-specific check results for a changed vote.**
The specification supplies no executable changed-vote test for the workflow.
Supply contrasting runs before using [the release comparison](../delivery/verify-release.md#proposal--compare-a-passing-run-with-a-running-build).

**Missing — inspect a decision across a call boundary.**
The specification has no executable voting rule or repair patch.
Verify the proposed call boundary against the eventual source and supply a repeatable fixture.

**Missing — read current choices for one poll.**
QR-001 proposes SQL access but supplies no schema, current-choice view or fixtures.
Validate the query against a real build and check the second poll independently.

**Missing — inspect a vote acknowledgement and a results response.**
The specification describes refresh and visibility after closure.
It provides neither runnable pages nor response schemas.
Verify the acknowledgement fields and results format before preparing captures.

**Missing — compare owner and non-owner actions on an open resource.**
The poll rules specify owner-only management, but the pilot has no running sessions, close action or state lookup.
Supply a resettable open poll and check both decision and resulting state.

**Missing — replay the same actions with different assertions.**
The pilot describes the change but has no executable variants or assertions.
Verify the four outcomes against the same seed before using the exercise.

**Missing — trace one result across component boundaries.**
No teacher results route, source layout or runnable trace is supplied.
Confirm the proposed diagram against the implementation, including teacher access after closure and the point where the body is encoded.

**Missing — account for every scheduled request in a timed run.**
The pilot lacks an executable results endpoint, seeded workload and test.
Verify the closed poll tally and check every response against it before evaluating timing.

## Rehearse a changed case

Time the guided attempt and the repeat separately with first-year students.
Record which decisions staff supplied and how much time went to setup, resets, deployment, the debugger, the checker and TA waits.
On the repeat, remove decision prompts and ask students to explain their choice of evidence.

If the two attempts exceed the investigation budget, try prepared snapshots or prebuilt candidates first.
Keep separate replays for the comparison and verification.
If students still need prompts, reduce the number of decisions and repeat the trial.

### Worked example — Lecture Polls

Choose one substitution for a repeat within the existing investigation budget.
These are trial options for instructors.

| Decision                       | Changed case                                                                           | How to make room                                          |
| ------------------------------ | -------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| Select the applicable rule     | Change which release is active and ask whether the rules agree on a vote switch.       | Replace a second voter ordering with two release cards.   |
| Interpret CI results           | Compare a build failure with a test setup failure. Identify which checks never ran.    | Use saved logs during deployment.                         |
| Locate a decision              | After finding the tally, find where voting closes.                                     | Replace diagram annotation with source navigation.        |
| Verify recovery                | Recover the API and then the web service. Check the original vote after each recovery. | Prepare both failures and time the readiness waits.       |
| Respond to credential exposure | Compare a draft containing a session cookie with a screenshot already shared.          | Use synthetic excerpts instead of another session replay. |
| Reconcile a metric             | Count one request and then two from event lists that include duplicate records.        | Use saved rows while the workload runs.                   |

## Environment checks

These checks cover the student setup for proposed exercises.
Record results for scheduled exercises in the [rehearsal record](../helpers/README.md#record-a-judgment-or-rehearsal).

### Shared lab environment

The [VM specification](https://github.com/inno-s27-set/lab-vms/blob/5625ab5c65f34e9d0905712f6022f04cbeb81a8a/README.md) supplies rootless Docker and Compose.
The [guest check](https://github.com/inno-s27-set/lab-vms/blob/5625ab5c65f34e9d0905712f6022f04cbeb81a8a/tests/guest-smoke.sh#L59) checks the Compose version.
The [QEMU test](https://github.com/inno-s27-set/lab-vms/blob/5625ab5c65f34e9d0905712f6022f04cbeb81a8a/tests/qemu-smoke.py#L467) brings a different stack down and back up.
See the [lab lifecycle](../delivery/lab-lifecycle.md#environment-responsibilities) for laptop, CI and staging responsibilities.
Verify exercise-specific behavior on the exact release and platform used by students.

For [vote storage](../plans/plan/PLAN-03/brief.md#exlab-03ex-03), check restart, replacement, mount coverage and volume reattachment separately on the [student laptop](../constraints/con/personal-laptops.md) and [staging VM](../constraints/con/staging-vm-resources.md).
For [staging reachability](../plans/plan/PLAN-04/brief.md#exlab-04ex-02), verify the binding change, direct requests from both hosts, distinct events and the private log tunnel on the [university network](../constraints/con/deployment-access.md).
These controls remain unverified.

### Release comparison

**Unverified — identify the running build independently of the checkout.**
On the assigned VM, advance the checkout to the binding patch and probe the running build over loopback.
It should still report the original revision until redeployment, then report the patched commit.
The [submission check](../assessment/assessment.md#matching-a-deployment-to-a-submission) requires redeployment for configuration changes.

**Unverified — inspect revision-specific check results.**
VM smoke tests leave workflow access untested.
Use a student fork and verify read access to both run logs, including exact test selection and revisions.

### Local debugging

**Unverified — inspect a decision across a call boundary.**
On a student laptop, launch one worker without reload and confirm that a browser request pauses in that process.
Inspect the stack and result, resume and verify that the browser receives the response.

### Database access

**Unverified — read current choices for one poll.**
With student permissions, open the practice data in pgAdmin and run the filtered query.
Check the database identity and refresh after a separate writer commits.

### Browser investigation

**Unverified — inspect a vote acknowledgement and a results response.**
On a student laptop, keep the owner and voter signed in separately for [the browser comparison](../delivery/trace-vote.md#compare-the-vote-exchange-with-the-results-page).
Use the voter’s Network panel to read the vote acknowledgement and, after the owner closes voting, match a fresh results response to the poll on the refreshed page.

### Account separation

**Unverified — compare owner and non-owner actions on an open resource.**
On a student laptop, rehearse with isolated browser profiles for the two teachers and voter.
Verify each active identity after switching profiles and reset the fixture before repeating.

### Test execution

**Unverified — replay the same actions with different assertions.**
On a student laptop run both named cases in either order.
Confirm fixture reset, revision and test selection, and distinguish a failed assertion from a setup error.

### Results trace

**Unverified — trace one result across component boundaries.**
On a student laptop, disable automatic retries and trace one owner request for [poll 17](../delivery/trace-vote.md#find-the-first-wrong-value-on-the-return-path) per run.
Use the [local debugger](#local-debugging) to show the handler frame, service arguments, branch taken for each choice and returned counts.
Inspect the encoded body, resume before timeout and match the fresh HTTP response to the settled page.
Start with a correct build, restore the same closed poll and repeat at the same breakpoints with only the supplied response mapping defect enabled.
Both runs must return Ana B and Ben A from the repository and A = 1, B = 1 from the service.
Verify that the encoded body, HTTP response and page all change from A = 1, B = 1 to A = 2, B = 0.

### Timed results

**Unverified — account for every scheduled request in a timed run.**
Rehearse with a separate client and the assigned VM.
Verify ten sessions, actual start spacing, warm-up exclusion and all 1,000 outcomes including timeouts.
Confirm the client measures through body receipt and can keep pace under delays.
