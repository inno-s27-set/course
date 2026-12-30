<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/*.ncl, design/curriculum/knowledge.ncl, design/plans/plan/PLAN-*/plan.ncl or their imports instead.
Regenerate with render_scope.py.
-->

# What should I be able to do?

Choose a skill and try the action before reading the evidence.
Use the [independent practice cases](../practice.md) to try a changed situation.

Guided practice gives you help.
Independent practice leaves the decision to you.
A demonstration alone counts as neither.
Links show planned opportunities.
Incomplete plans may leave practice unrecorded.

For confirmed requirements, see [assessment and passing SET](../assessment.md) and [what to show in the investigation](../exam.md#session-10-investigation).

The target describes a learning goal.
A proposed minimum is still under review.
Pending means the level is undecided.
When neither a level nor practice is recorded, the basic example gives you a starting point.

- [Communicate evidence for a decision](#communicate-evidence-for-a-decision)
- [Determine which requirement applies](#determine-which-requirement-applies)
- [Diagnose the cause of a discrepancy](#diagnose-the-cause-of-a-discrepancy)
- [Judge whether a check can detect a violation](#judge-whether-a-check-can-detect-a-violation)
- [Evaluate competing repairs](#evaluate-competing-repairs)
- [Explain how code transforms an input](#explain-how-code-transforms-an-input)
- [Inspect stored state for a specific case](#inspect-stored-state-for-a-specific-case)
- [Interpret a CI run](#interpret-a-ci-run)
- [Judge compliance with supplied quality criteria](#judge-compliance-with-supplied-quality-criteria)
- [Localize a service reachability failure](#localize-a-service-reachability-failure)
- [Locate code by responsibility](#locate-code-by-responsibility)
- [Prepare a focused change for review](#prepare-a-focused-change-for-review)
- [Prevent credential disclosure](#prevent-credential-disclosure)
- [Reconcile a metric with its source records](#reconcile-a-metric-with-its-source-records)
- [Recover one service without losing state](#recover-one-service-without-losing-state)
- [Reproduce a discrepancy](#reproduce-a-discrepancy)
- [Run a known revision](#run-a-known-revision)
- [Trace system behavior](#trace-system-behavior)
- [Verify an access rule](#verify-an-access-rule)
- [Verify a deployed revision](#verify-a-deployed-revision)

## Communicate evidence for a decision

### Specify how to repeat the check

Target pending · Minimum pending

**Basic** — Use the report template to explain how to repeat a supplied run.

**Evidence** — Revision, fixture, input and ordered steps for that run.

No practice recorded at this level.

### Support a recommendation with observations

Target pending · Minimum pending

**Basic** — Given a rule and prediction, explain how a marked result supports the suggested action.

**Evidence** — A sentence connecting the rule, prediction, observed value and action.

No practice recorded at this level.

### Explain what evidence is still needed

Target pending · Minimum pending

**Basic** — Given a missing observation, explain which question it would answer.

**Evidence** — An open question and the result that would resolve it.

No practice recorded at this level.

## Determine which requirement applies

### Match a case to the scope of a rule

Target pending · Minimum pending

**Basic** — Use marked scope fields to explain which rule covers a given action.

**Evidence** — Release, actor and starting state matched to the clause.

No practice recorded at this level.

### Derive a result from each applicable clause

Target pending · Minimum pending

**Basic** — Follow a supplied clause through a familiar action and explain the expected state.

**Evidence** — The starting state, clause and resulting state.

No practice recorded at this level.

### Distinguish replacement from a live conflict

Target pending · Minimum pending

**Basic** — Given a marked replacement notice, explain why the older result no longer governs.

**Evidence** — The superseded clause and its effective replacement.

No practice recorded at this level.

## Diagnose the cause of a discrepancy

### Explain why two causes fit the symptom

Proposed target at intermediate level · Proposed minimum at basic level

**Basic** — Given a lost write and a counting error, explain how either could leave the tally unchanged after a vote changes.

**Evidence** — Two explanations that each connect a different fault to the unchanged tally.

Independent in [Week 7](weeks.md#week-7)

**Intermediate** — For a different failed update, independently choose two plausible causes and explain how each produces the reported result.

**Evidence** — Two causes selected by the student and a sequence of events linking each to the reported result.

No practice recorded at this level.

### Choose a distinguishing observation

Proposed target at intermediate level · Proposed minimum at basic level

**Basic** — Given a stored vote lookup, predict what it will show for a lost write and for a counting error.
Explain the difference.

**Evidence** — A prediction of the old choice for a lost write and the new choice for a counting error, with a reason for each.

No practice recorded at this level.

**Intermediate** — For a changed case, independently choose where to inspect the update.
Justify the predictions and compare them with the observed value.

**Evidence** — The chosen inspection point, two distinct predictions and the observed value that favors one cause.

No practice recorded at this level.

### Explain the mechanism

Proposed target at intermediate level · Proposed minimum at intermediate level

**Basic** — Given matched traces of a vote change, follow the marked operation and explain how it produces the wrong tally.

**Evidence** — A trace from the marked operation to the wrong tally that identifies where the count diverges.

Guided in [Week 3](weeks.md#week-3), [Week 7](weeks.md#week-7)

**Intermediate** — On a changed input, independently match observations across a boundary and use them to explain both the failure and a working comparison.

**Evidence** — Matched inputs and outputs on both sides of the boundary for each case and a causal explanation of the difference.

No practice recorded at this level.

### Identify evidence against the preferred explanation

Proposed target at intermediate level · Proposed minimum at basic level

**Basic** — Given the lost write explanation and a fresh stored vote lookup, explain why finding the new choice would undermine that explanation.

**Evidence** — An explanation of why a fresh read of the new choice contradicts the claim that the write was lost.

Guided in [Week 7](weeks.md#week-7)

**Intermediate** — On a changed case, independently select a check and justify which result would contradict the proposed mechanism.

**Evidence** — A chosen check, a possible result and the precise step in the proposed mechanism it would contradict.

No practice recorded at this level.

## Judge whether a check can detect a violation

### Identify what a check observes

Target pending · Minimum pending

**Basic** — Given a marked assertion, explain which input it exercises and which values it compares.

**Evidence** — The input and both operands of the comparison.

No practice recorded at this level.

### Show how a violation can pass

Target pending · Minimum pending

**Basic** — Given a wrong distribution with the right total, explain why the supplied check passes.

**Evidence** — A violated clause and the equal totals compared by the assertion.

Independent in [Week 7](weeks.md#week-7)

### Revise and verify a check

Target pending · Minimum pending

**Basic** — Using a supplied exact comparison, adapt the example and explain its results on correct and incorrect outputs.

**Evidence** — The edited assertion, a rejection, an acceptance and one untested case.

Guided in [Week 7](weeks.md#week-7)

## Evaluate competing repairs

### Predict each patch’s behavior

Target pending · Minimum pending

**Basic** — Given highlighted edits, explain what each patch will return for the reported case.

**Evidence** — One predicted result per patch tied to the changed operation.

Guided in [Week 7](weeks.md#week-7)

### Test competing patches under comparable conditions

Target pending · Minimum pending

**Basic** — Reset before testing each patch on the supplied case and explain why each needs its own run.

**Evidence** — Separate results with the same recorded initial state and input.

Guided in [Week 7](weeks.md#week-7)

### Justify each patch’s result against mandatory criteria

Target pending · Minimum pending

**Basic** — Use the supplied criteria table to judge each patch and explain which observations justify the verdicts even for an exact reversal.

**Evidence** — An observation and verdict for each required row, including the reversal.

Guided in [Week 7](weeks.md#week-7)

### Determine which patches qualify

Target pending · Minimum pending

**Basic** — Given a failed mandatory check, explain why the affected patch cannot qualify.

**Evidence** — The excluded candidate and decisive failure.

No practice recorded at this level.

### Weigh tradeoffs among qualifying patches

Target pending · Minimum pending

**Basic** — Given two eligible patches and a stated priority, explain the cost of the preferred option.

**Evidence** — The gain and sacrifice linked to the priority.

No practice recorded at this level.

### Apply and verify the selected repair

Target pending · Minimum pending

**Basic** — Follow the supplied application steps and explain both replay results.

**Evidence** — Applied patch identity and expected and actual results for the failure and working case.

No practice recorded at this level.

## Explain how code transforms an input

### Identify the operation that determines the result

Target pending · Minimum pending

**Basic** — Use a marked loop to explain which update sets the final count.

**Evidence** — A source line and the iteration that makes it decisive.

No practice recorded at this level.

### Predict values around an operation

Target pending · Minimum pending

**Basic** — Complete a supplied trace row and explain the change.

**Evidence** — The value immediately before and after the marked operation and the arithmetic or rule used.

Guided in [Week 1](weeks.md#week-1)

### Explain prediction differences using execution

Target pending · Minimum pending

**Basic** — Run the supplied example and explain how the marked line accounts for the observed value.

**Evidence** — Predicted and actual values linked to a source expression.

Guided in [Week 2](weeks.md#week-2)

## Inspect stored state for a specific case

### Choose a record that distinguishes outcomes

Target pending · Minimum pending

**Basic** — Using the supplied schema and two candidate rows, explain which belongs to the vote change.

**Evidence** — The poll and voter identifiers and the alternatives they distinguish.

No practice recorded at this level.

### Compare stored state around an action

Target pending · Minimum pending

**Basic** — Follow the marked keys in the supplied rows before and after a vote and explain the difference.

**Evidence** — Matching keys and both observed choices.

Guided in [Week 3](weeks.md#week-3), [Week 7](weeks.md#week-7)

**Intermediate** — For another poll, choose which rows to compare and explain how the keys isolate the action.

**Evidence** — The chosen keys and matched rows before and after the action.

Independent in [Week 7](weeks.md#week-7)

### Interpret storage evidence against a prediction

Target pending · Minimum pending

**Basic** — Given two predictions, explain which one the observed row supports.

**Evidence** — The matching value and a statement of what the display could still show.

No practice recorded at this level.

### Join records on the intended keys and verify the number of matches per source record

Target pending · Minimum pending

**Basic** — Apply the given join predicate to supplied rows and explain the match count for each source row.

**Evidence** — Show the predicate, original keys and matching right-hand IDs for each key.

No practice recorded at this level.

### Run a read-only query in psql

Target pending · Minimum pending

**Basic** — Run a prepared query at the psql prompt and capture its result.

**Evidence** — Show the executed statement and the returned columns and rows or empty result.

Guided in [Week 7](weeks.md#week-7) · Independent in [Week 7](weeks.md#week-7)

**Intermediate** — Adapt a lookup in psql for another voter while retaining the poll filter.

**Evidence** — Show the revised predicate and returned poll, voter and choice in the transcript.

Independent in [Week 7](weeks.md#week-7)

### Run a read-only query in pgAdmin

Target pending · Minimum pending

**Basic** — Execute a prepared statement in the pgAdmin Query Tool and locate the returned rows.

**Evidence** — Show the selected statement and its Data Output columns and values.

No practice recorded at this level.

## Interpret a CI run

### Match a CI run to a change

Target pending · Minimum pending

**Basic** — Use highlighted log headers to explain which run belongs to the supplied revision and event.

**Evidence** — Matching revision and trigger fields.

Guided in [Week 2](weeks.md#week-2)

### Locate the step that stopped a job

Target pending · Minimum pending

**Basic** — Follow a marked workflow path and explain the diagnostic at the failed step.

**Evidence** — Job, step and quoted diagnostic.

No practice recorded at this level.

### Determine check outcomes and the next action

Target pending · Minimum pending

**Basic** — Use supplied status labels to explain why a skipped check has no result and what to do next.

**Evidence** — Passed, failed and skipped checks with a log-supported next step.

No practice recorded at this level.

### Inspect a GitHub Actions run

Target pending · Minimum pending

**Basic** — Open the named GitHub Actions job and locate its trigger, ref, checkout and check output.

**Evidence** — Show the run URL and fields with the command and its result or skipped status.

Guided in [Week 2](weeks.md#week-2)

## Judge compliance with supplied quality criteria

### Choose a measurement and predict acceptance

Target pending · Minimum pending

**Basic** — Use a marked threshold to explain what to measure and predict an acceptable reading before the run.

**Evidence** — A metric, unit and acceptable range recorded in advance.

No practice recorded at this level.

### Judge each criterion from a run

Target pending · Minimum pending

**Basic** — Complete a supplied results table and explain the verdict against each threshold.

**Evidence** — Conditions, expected and actual values and a verdict per row.

Guided in [Week 7](weeks.md#week-7)

### Decide whether to leave the system unchanged

Target pending · Minimum pending

**Basic** — Given a passing run, explain why it supports keeping the system under those conditions.

**Evidence** — A recommendation tied to the tested fixture and criteria.

No practice recorded at this level.

## Localize a service reachability failure

### Map a service address from two locations

Target pending · Minimum pending

**Basic** — Use the supplied diagram to explain how two address and port pairs reach one service.

**Evidence** — Two locations, addresses and ports linked by the mapping.

No practice recorded at this level.

### Compare the same operation from two locations

Target pending · Minimum pending

**Basic** — Using the example probes, predict and explain the two responses for one operation.

**Evidence** — Paired predictions and actual responses with the operation held fixed.

Guided in [Week 4](weeks.md#week-4)

### Bound the failure and select a next probe

Target pending · Minimum pending

**Basic** — Given a marked successful hop and a failed request, explain which segment a supplied follow-up tests.

**Evidence** — Last success, first failure and the follow-up location.

No practice recorded at this level.

### Send a direct request with curl

Target pending · Minimum pending

**Basic** — Run the supplied direct curl request from the specified host and check the poll ID or connection outcome.

**Evidence** — Show the client, target and curl result with the returned ID or failure before HTTP.

Guided in [Week 4](weeks.md#week-4)

### Verify a direct route to a service

Target pending · Minimum pending

**Basic** — Check the supplied client destination against the live bindings and verify the expected record in a direct response.

**Evidence** — Show the bindings, client and destination, and the matching record ID without a tunnel or proxy.

Guided in [Week 4](weeks.md#week-4)

## Locate code by responsibility

### Find the handler for an action

Target pending · Minimum pending

**Basic** — Use a worked route to explain which handler receives the request.

**Evidence** — Method, path and handler registration.

Guided in [Week 7](weeks.md#week-7)

### Follow calls to the rule implementation

Target pending · Minimum pending

**Basic** — Follow marked calls and explain where the rule takes effect.

**Evidence** — An ordered chain from handler to decision line.

Guided in [Week 7](weeks.md#week-7)

### Distinguish a decision from forwarding or display

Target pending · Minimum pending

**Basic** — Given two marked lines, explain which computes the result and which displays it.

**Evidence** — The decision expression and the value passed onward.

No practice recorded at this level.

## Prepare a focused change for review

### Compare local changes with the requested scope

Target pending · Minimum pending

**Basic** — Use a marked task description to explain how the working tree and staged changes differ.

**Evidence** — A list of intended and unrelated edits with their staging status.

No practice recorded at this level.

### Stage only the intended edits

Target pending · Minimum pending

**Basic** — Stage the specified files in Git and explain which local work stays outside the staged change.

**Evidence** — Staged files and an intact unrelated edit in the working tree.

Guided in [Week 2](weeks.md#week-2)

### Justify the final staged change

Target pending · Minimum pending

**Basic** — Use a supplied checklist to explain one inclusion and one exclusion in the final diff.

**Evidence** — A staged edit and a preserved exclusion matched to the checklist.

Guided in [Week 1](weeks.md#week-1), [Week 2](weeks.md#week-2)

### Trace an approved change to its merge

Target pending · Minimum pending

**Basic** — Use a supplied checklist to match a pull request to its target, approved head and resulting merge.

**Evidence** — Target repository and branch, reviewer, approved revision and merge ID.

Guided in [Week 2](weeks.md#week-2)

### Apply or reverse a patch within the intended scope while preserving other work

Target pending · Minimum pending

**Basic** — Use git apply to apply and reverse the supplied patch and explain the changes.

**Evidence** — Show both checks and the two diffs at start, after application and after reversal, including empty results.

No practice recorded at this level.

### Check a patch against its parent change in Git

Target pending · Minimum pending

**Basic** — Compare the named commit with its parent in Git and check the supplied patch in reverse without applying it.

**Evidence** — Show the affected hunk and the result of git apply --reverse --check.

Guided in [Week 2](weeks.md#week-2)

### Review a protected pull request on GitHub

Target pending · Minimum pending

**Basic** — Check the supplied GitHub pull request target, observe the blocked merge and review the specified head with a partner.

**Evidence** — Show the target, blocking rule, reviewer and approved head on GitHub.

Guided in [Week 2](weeks.md#week-2)

## Prevent credential disclosure

### Identify sensitive fields and their audiences

Target pending · Minimum pending

**Basic** — Use the supplied field guide to explain which sample values are sensitive and who can see them.

**Evidence** — Field names and the audience for each copy, with values withheld.

No practice recorded at this level.

### Prepare a safe diagnostic excerpt

Target pending · Minimum pending

**Basic** — Apply a supplied masking example and explain why the remaining fields help investigation.

**Evidence** — A sanitized excerpt retaining the operation and failure detail.

No practice recorded at this level.

### Choose a response to possible disclosure

Target pending · Minimum pending

**Basic** — Use the reporting guide to explain the difference between a private draft and an already shared copy.

**Evidence** — Two response choices with the notification and replacement trigger.

No practice recorded at this level.

## Reconcile a metric with its source records

### Match source records to the claim

Target pending · Minimum pending

**Basic** — Use marked dashboard filters to explain which records belong in the count.

**Evidence** — Environment, time window and filters with an included and excluded record.

Guided in [Week 7](weeks.md#week-7)

### Group records by the claimed counting unit

Target pending · Minimum pending

**Basic** — Using a supplied identifier, explain why repeated events may count once.

**Evidence** — A grouping showing events and distinct entities.

No practice recorded at this level.

### Recompute and explain the reported value

Target pending · Minimum pending

**Basic** — Follow a supplied calculation and explain how a marked duplicate affects the dashboard comparison.

**Evidence** — A recomputed count and the duplicate’s contribution to the difference.

Guided in [Week 7](weeks.md#week-7)

## Recover one service without losing state

### Establish a recovery baseline

Target pending · Minimum pending

**Basic** — Use the supplied probes to explain what must be preserved before intervention.

**Evidence** — The symptom, service status, database uptime and a saved vote’s identity and value.

Guided in [Week 3](weeks.md#week-3)

### Limit recovery to the affected service

Target pending · Minimum pending

**Basic** — Use a marked service map to explain and perform the supplied single-service restart.

**Evidence** — The chosen service, restart operation and unaffected dependency.

Guided in [Week 3](weeks.md#week-3)

### Verify recovery and state continuity

Target pending · Minimum pending

**Basic** — Follow the replay checklist and explain how each observation compares with the baseline.

**Evidence** — Request result, database uptime comparison and the same vote by identity and value.

Guided in [Week 3](weeks.md#week-3)

### Control a single service with Docker Compose

Target pending · Minimum pending

**Basic** — Run the supplied Docker Compose restart or stop and start sequence for one service.

**Evidence** — Show the targeted command and the service status or readiness result.

Guided in [Week 3](weeks.md#week-3)

### Collect live Docker mount readings

Target pending · Minimum pending

**Basic** — Run the supplied inspection helper and locate the live database container and its Docker mount fields.

**Evidence** — Show the current container ID and the source and destination of each reported mount.

Guided in [Week 3](weeks.md#week-3)

### Distinguish restart from replacement in recorded service data

Target pending · Minimum pending

**Basic** — Compare the marked container IDs and start times across two observations.

**Evidence** — Identify an unchanged instance, a later start on the same ID or a replacement ID for each service.

Guided in [Week 3](weeks.md#week-3)

### Determine which storage receives a write from recorded paths

Target pending · Minimum pending

**Basic** — Match a supplied write directory to the recorded mount destinations.

**Evidence** — Name the covering source or identify a write to the container layer when no mount covers the path.

Guided in [Week 3](weeks.md#week-3)

### Verify a retried save by key

Target pending · Minimum pending

**Basic** — Repeat the supplied save and read back the changed and control records.

**Evidence** — Show the retry result and both keys with their resulting values.

Guided in [Week 3](weeks.md#week-3)

## Reproduce a discrepancy

### Justify the expected result

Target pending · Minimum pending

**Basic** — Use the supplied clause to explain the expected counts after a vote changes.

**Evidence** — A cited rule and the expected counts derived from it.

No practice recorded at this level.

### Reproduce and record the symptom

Target pending · Minimum pending

**Basic** — Follow the reset and input sequence and explain where the observed result differs.

**Evidence** — Starting fixture, ordered inputs, expected and actual results.

Guided in [Week 2](weeks.md#week-2)

### Find a nearby working case

Target pending · Minimum pending

**Basic** — Run a supplied comparison and explain what changed from the failing case.

**Evidence** — Paired outcomes and the changed input or starting condition.

Guided in [Week 2](weeks.md#week-2)

## Run a known revision

### Match a checkout to the requested revision

Target pending · Minimum pending

**Basic** — Compare the revision shown for the marked directory with the requested identifier and explain the result.

**Evidence** — Working path, requested identifier and actual identifier.

Guided in [Week 1](weeks.md#week-1), [Week 2](weeks.md#week-2), [Week 4](weeks.md#week-4)

### Start a repeatable smoke check

Target pending · Minimum pending

**Basic** — Follow the supplied start and reset instructions, run the example smoke test and explain what it exercises.

**Evidence** — Launch directory, reset result, test command and observed output.

Guided in [Week 1](weeks.md#week-1)

### Distinguish a startup failure from an incorrect result

Target pending · Minimum pending

**Basic** — Use the supplied run records to distinguish a missing script from a completed run with incorrect output.

**Evidence** — Standard output, standard error and exit status for both runs, with the expected result and a reason for each verdict.

Guided in [Week 1](weeks.md#week-1)

### Judge readiness from revision and test evidence

Target pending · Minimum pending

**Basic** — Use supplied output and exit status to explain why a passing test can accompany a revision mismatch.

**Evidence** — Both test signals and an explicit mismatch report.

No practice recorded at this level.

### Activate the locked project shell in the intended session

Target pending · Minimum pending

**Basic** — Run nix develop in a fresh terminal and explain the change in command lookup.

**Evidence** — Show the project directory, activation result and executable paths before and after activation.

Guided in [Week 1](weeks.md#week-1)

### Verify which interpreter executes the case

Target pending · Minimum pending

**Basic** — Resolve the supplied command in the shell and explain which Python interpreter ran the first case.

**Evidence** — Show the lookup, running executable, version and output.

Guided in [Week 1](weeks.md#week-1)

### Capture a command’s output, diagnostics and exit status separately

Target pending · Minimum pending

**Basic** — In the shell, redirect both streams and save the status immediately.

**Evidence** — Label the invocation, two files and code and explain an empty stream.

Guided in [Week 1](weeks.md#week-1)

### Run a supplied command in the intended shell

Target pending · Minimum pending

**Basic** — Enter the given command in the specified shell and recognize when the shell cannot find the executable.

**Evidence** — Show the shell and command with its output or the shell’s lookup error.

Guided in [Week 1](weeks.md#week-1)

### Read Docker client and server availability

Target pending · Minimum pending

**Basic** — Read docker version output and distinguish a responding server from a client reporting a connection failure.

**Evidence** — Point to the Client section and either the Server section or the connection error.
Leave the cause open.

Guided in [Week 1](weeks.md#week-1)

### Check the starting state of an application

Target pending · Minimum pending

**Basic** — Follow the supplied reload check for the named user and verify both records are in their expected starting state.

**Evidence** — Show the active user and the state of each named record after reload.

Guided in [Week 7](weeks.md#week-7)

### Open an SSH session on the assigned host

Target pending · Minimum pending

**Basic** — Use the supplied SSH destination and check which host answers.

**Evidence** — Show the destination and remote host identity against the assignment.

Guided in [Week 4](weeks.md#week-4)

## Trace system behavior

### Predict a visible state change

Target pending · Minimum pending

**Basic** — Use a marked request path to explain which state should change and where to observe it.

**Evidence** — A predicted value and its observation point.

No practice recorded at this level.

### Match observations across a boundary

Target pending · Minimum pending

**Basic** — Use highlighted identifiers to explain which request and write belong together.

**Evidence** — Paired observations and the shared identifier.

Guided in [Week 7](weeks.md#week-7)

### Identify agreement or divergence in a trace

Target pending · Minimum pending

**Basic** — Compare a supplied prediction with a marked observation and explain the difference.

**Evidence** — Expected and actual values at the marked boundary.

Guided in [Week 2](weeks.md#week-2), [Week 7](weeks.md#week-7)

### Correlate a page response with the serving revision

Target pending · Minimum pending

**Basic** — Match the supplied response identifier to a request log and compare its revision label with the recorded checkout.

**Evidence** — Show the shared request ID, logged label and checkout identifier.

Guided in [Week 7](weeks.md#week-7)

### Follow labelled links in a browser

Target pending · Minimum pending

**Basic** — Open each supplied link from the list in a browser and read the destination and revision shown on the page.

**Evidence** — Pair each label with its displayed record ID and build ID or missing identifier.

Guided in [Week 2](weeks.md#week-2)

### Read a prepared OpenObserve event view

Target pending · Minimum pending

**Basic** — Refresh the supplied OpenObserve view for a request and locate matching entries or report no visible match.

**Evidence** — Show the filtered window and the visible time, path and status or an empty result.

Guided in [Week 4](weeks.md#week-4)

### Match a response to an application event

Target pending · Minimum pending

**Basic** — Use the given time window, path and status to match a response to a fresh application event.

**Evidence** — Pair the request and event with all three matching fields.

Guided in [Week 4](weeks.md#week-4)

## Verify an access rule

### Choose comparable authorized and restricted sessions

Target pending · Minimum pending

**Basic** — Use the supplied ownership labels to explain which teacher may close the poll.

**Evidence** — Two session identities, the same poll and the applicable permission for each.

No practice recorded at this level.

### Compare responses and resulting state

Target pending · Minimum pending

**Basic** — Follow the reset instructions and explain the results of both close requests.

**Evidence** — Equivalent open states, responses and final states for each teacher.

No practice recorded at this level.

### Judge whether the rule was enforced

Target pending · Minimum pending

**Basic** — Given a working control, explain whether a denial and the final state agree.

**Evidence** — A verdict citing the control and the restricted attempt’s actual effect.

No practice recorded at this level.

## Verify a deployed revision

### Match the served build to the reviewed revision

Target pending · Minimum pending

**Basic** — Use a marked build lookup to explain how the target identifier compares with review and CI records.

**Evidence** — Endpoint, reviewed revision, tested revision and returned build identifier.

Guided in [Week 2](weeks.md#week-2)

### Check required behavior at the target endpoint

Target pending · Minimum pending

**Basic** — Follow a supplied staging replay and explain the result against the requirement.

**Evidence** — Target URL, input, expected and observed behavior.

Guided in [Week 2](weeks.md#week-2)

### Report build identity and behavior separately

Target pending · Minimum pending

**Basic** — Given a passing scenario and no build identifier, explain why identity remains unresolved.

**Evidence** — A behavior verdict and a separate unknown identity finding.

Guided in [Week 2](weeks.md#week-2)

### Compare the running release with the requested revision

Target pending · Minimum pending

**Basic** — Compare the build ID from the given endpoint with the requested commit independently of the checkout.

**Evidence** — Show the endpoint, requested ID and returned ID or explain why a missing ID leaves identity open.

Guided in [Week 2](weeks.md#week-2), [Week 4](weeks.md#week-4)

[Skills](skills.md) · [Knowledge](knowledge.md) · [Weeks](weeks.md) · [Student views](README.md)
