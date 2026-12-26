# Individual evidence by competency in the exam pilot

Use this guide with the [exam report](exam.md#proposed-report-in-the-assigned-repository) and [TA grading guide](grading.md#proposed-minimums).
The pilot proposes six required competencies. Adoption of a [learning target](../competencies/README.md) is a separate decision.
Apply the [conditions for independent work](../delivery/independent-work.md#conditions-for-independent-work) when judging the student's contribution.

## What the exam can establish

Judge each indicator separately and record any guidance supplied.
Leave unobserved actions unclassified. Proficiency levels alone do not set passing requirements.

Count an action as assessed for everyone only if every variant requires it, each student supplies attributable evidence and a marker checks it against explicit criteria within the available time.
Try to construct a passing route that skips the action.

> **Example — Lecture Polls.**
> A student can trace a request from browser to handler and diagnose a counting error without querying storage.

Rotating cases across the group cannot establish that every student performed the action.

The [individual evidence map](../assessment/assessment.md#individual-evidence-in-the-exam-pilot) and [proposed minimums](../assessment/grading.md#proposed-minimums) govern the pilot.
Investigation covers reproduction, tracing and diagnosis.
Evaluation covers repairs, compliance and the ability of a check to detect violations.
The third minimum, independence, requires live reasoning on a changed case.
All three would be required to pass.
There is no separate pass mark per record.
Guided practice, automatic results and quiz answers cannot replace the individual evidence.

With [one TA for 25 students](../assessment/exam.md#defense-capacity), mark the frozen reports and repairs outside the defense.
Each six-minute slot allows five minutes for one replay, predictions for both repairs, a check and a proposed next check.
Recording and transitions take the final minute.

> **Example — exam pilot.**
> If nobody defends early, 25 six-minute slots take 150 of the available 180 minutes.
> That leaves 30 minutes in reserve.

The TA cannot independently recheck every claim live.
If students need more time, trial a faster fixture or add capacity before adopting the minimums.

These are planned assessment opportunities.
[Timing and marker agreement](../assessment/grading.md#pilot-before-setting-policy) still need validation.
A pass under the proposed minimums would support a judgment about one incident and one changed case.
It would leave other boundaries, tools and decisions untested.

> **Example — exam pilot.**
> Every variant includes a qualifying patch, so a pass cannot show whether a student knows when to reject every repair.

The [two lab checks](../assessment/assessment.md#frequency) require participation.

> **Example.**
> Students can show a service or a revision, then match a request to a parameter, row or log.

Both checks can be completed with guidance.
Automated checks establish behavior on tested inputs and quizzes assess reasoning about supplied evidence.
None establishes that every student can independently perform a particular tool operation.

## Required

Every student supplies this evidence on the assigned incident.

### [Diagnose the cause of a discrepancy](../competencies/cmp/diagnose-discrepancy.md)

Competing predictions and causal explanation.

**Individual submission.**
Report two causes, their distinct predictions and the observation that favors one.
Explain the faulty operation and why the comparison works.

**Proposed minimum for Investigation.**
The mechanism must account for both cases.
Students may cite the patch that revealed the cause.
Assess how the evidence distinguishes the explanations without requiring original hypotheses or a particular order of discovery.

Students may have seen the repair. Credit their reasoning even when the causes were supplied.
A supplied lookup shows interpretation. To assess independent selection, leave the inspection point open on a changed case.
When students use supplied traces, record who matched the observations and who explained the difference.

### [Judge whether a check can detect a violation](../competencies/cmp/evaluate-check.md)

Missed violation and adapted check on both outcomes.

**Individual submission.**
Show why the supplied check passes a violation.
Report runs of the adapted check on the wrong and compliant results and name a remaining gap.

**Proposed minimum for Evaluation.**
Demonstrate that the revision catches the missed violation while accepting the compliant result.
One successful adaptation gives limited evidence about other kinds of gaps.

### [Evaluate competing repairs](../competencies/cmp/evaluate-repairs.md)

Verified repair and live predictions for both candidates.

**Individual submission.**
Report how the candidates differ, test a plausible wrong repair against the preferred one and submit the selected change with before and after results for both cases.

**Proposed minimum for Evaluation.**
Justify and verify the applied repair.
The pilot guarantees a qualifying patch, so it cannot test rejecting all repairs and may offer no tradeoff between acceptable ones.

### [Judge compliance with supplied quality criteria](../competencies/cmp/judge-compliance.md)

Verdicts against supplied criteria.

**Individual submission.**
Report the conditions, expected and measured values and verdict for each mandatory criterion.
Explain what the measurements leave open.

**Proposed minimum for Evaluation.**
Support acceptance of the selected repair against every mandatory criterion.
An unknown mandatory result leaves acceptance unresolved.
A repair case need not test the decision to leave a system unchanged.

### [Reproduce a discrepancy](../competencies/cmp/reproduce-discrepancy.md)

Failure and working comparison.

**Individual submission.**
Record the initial state, inputs and expected and observed counts for the failure and working comparison in the report.

**Proposed minimum for Investigation.**
A reproducible pair of cases anchors the diagnosis.
The report alone cannot show who set up the environment.

### [Trace system behavior](../competencies/cmp/trace-behavior.md)

Matched observations across one boundary.

**Individual submission.**
Choose a relevant boundary and report values on both sides tied to the same input.
Explain whether they match the prediction.

**Proposed minimum for Investigation.**
The matched observations must help test the explanation.
A request trace may leave the student’s ability to follow a loop unobserved.

## Partial

The exam requires part of the action. The demonstration below would cover more of the target.

### [Communicate evidence for a decision](../competencies/cmp/communicate-evidence.md)

Explanation required, teammate replay untested.

**Possible individual demonstration.**
Independently hand over a changed case.
Explain why correct counts without elapsed time leave the latency verdict open and specify what to measure.

**Passing minimum.**
None proposed for this target.
The exam requires explanations within investigation, evaluation and live reasoning.
It does not ask a colleague to replay the handover.

## Not required

Students can complete the exam without demonstrating these actions. The examples describe possible individual checks.

### [Determine which requirement applies](../competencies/cmp/determine-requirement.md)

Resolving the rule for a given case.

**Possible individual demonstration.**
For a changed release, compare “only the owner may close” with “any teacher may close”.
Use a second teacher to show the conflict if both rules remain active and give the verdict if the first was retired.

**Passing minimum.**
None proposed for this target.
The exam supplies the mandatory criteria for the incident.

### [Explain how code transforms an input](../competencies/cmp/explain-transformation.md)

Predicting a value through code.

**Possible individual demonstration.**
For a different vote sequence, identify the executed assignment and explain its effect on the voter entry and final counts.

**Passing minimum.**
None proposed for this target.
A trace across components can satisfy [CMP:trace-behavior](../competencies/cmp/trace-behavior.md) without showing how the student reads a loop.

### [Inspect stored state for a specific case](../competencies/cmp/inspect-stored-state.md)

Selecting and interpreting a stored row.

**Possible individual demonstration.**
For a different voter, show the query and both observations.
Explain why inspecting an unchanged voter cannot establish whether the switch persisted.

**Passing minimum.**
None proposed for this target.
The exam allows students to choose a different boundary or tool.
A correct diagnosis can leave SQL use unobserved.

### [Interpret a CI run](../competencies/cmp/interpret-ci-run.md)

Distinguishing failed and skipped checks.

**Possible individual demonstration.**
Inspect a run where unit tests passed but API setup failed.
Show which assertion results are missing and what to inspect before rerunning.

**Passing minimum.**
None proposed for this target.
Students can verify a candidate locally without reading a workflow.

### [Localize a service reachability failure](../competencies/cmp/localize-reachability-failure.md)

Comparing probes from two locations.

**Possible individual demonstration.**
For a changed mapping, show both targets and results.
Explain why a successful VM request and a laptop timeout alone cannot identify a firewall as the cause.

**Passing minimum.**
None proposed for this target.
An application fault in a reachable system can leave network troubleshooting unobserved.

### [Locate code by responsibility](../competencies/cmp/locate-code.md)

Finding the implementation from a route.

**Possible individual demonstration.**
Start from a vote request and show where the application decides whether voting is still open.
Explain why the handler alone does not settle the question.

**Passing minimum.**
None proposed for this target.
The exam can supply the relevant function or accept a trace using logs.

Following a disclosed change can demonstrate how the action reaches the operation.
Naming the changed line alone shows neither that trace nor independent location.
For independent evidence, observe the search for a related responsibility outside the supplied diff, with its location left open.

### [Prepare a focused change for review](../competencies/cmp/prepare-change.md)

Selecting edits for staging.

**Possible individual demonstration.**
On a changed example, show the staged and remaining edits and justify the boundary of the proposed change.

**Passing minimum.**
None proposed for this target.
The applied repair in [CMP:evaluate-repairs](../competencies/cmp/evaluate-repairs.md) does not establish independent staging.
Commit and push remain guided.

### [Prevent credential disclosure](../competencies/cmp/prevent-credential-disclosure.md)

Recognizing exposure before sharing.

**Possible individual demonstration.**
Review a mock screenshot already posted to a shared issue.
Identify the exposed session cookie, request invalidation and produce a safe replacement that retains the request ID.

**Passing minimum.**
None proposed for this target.
The exam can use evidence containing no sensitive fields.

### [Reconcile a metric with its source records](../competencies/cmp/reconcile-metric.md)

Checking what a dashboard counts.

**Possible individual demonstration.**
Inspect three error events for two failed requests by one voter.
Show why the event, request and voter counts differ.
Explain how an incomplete time window limits the result.

**Passing minimum.**
None proposed for this target.
The exam can supply measurements directly.

### [Recover one service without losing state](../competencies/cmp/recover-service.md)

Restoring service while preserving data.

**Possible individual demonstration.**
On a second instance with a stalled web service and a responsive API, choose the service to restart.
Verify the page, database uptime and a fresh vote saved before the fault.

**Passing minimum.**
None proposed for this target.
The exam can end with a verified patch and no operational recovery.

### [Run a known revision](../competencies/cmp/run-known-revision.md)

Choosing the right checkout.

**Possible individual demonstration.**
Show the selected path, revision, command and result.
Explain whether the run can be used to investigate the report.

**Passing minimum.**
None proposed for this target.
The exam supplies the starting repository.
A successful replay gives little evidence of choosing between checkouts.

### [Verify an access rule](../competencies/cmp/verify-access-rule.md)

Checking denial and legitimate access.

**Possible individual demonstration.**
For a different poll, identify the owner and show whether voting remains open after denial and closes after the owner acts.
Explain why a denial message alone is insufficient.

**Passing minimum.**
None proposed for this target.
The exam may sample a different quality criterion.
Checking vote counts tells us nothing about who is allowed to vote.

### [Verify a deployed revision](../competencies/cmp/verify-deployment.md)

Matching reviewed, tested and deployed revisions.

**Possible individual demonstration.**
Given a changed build, show all three identifiers and the observed counts.
Explain how a stale build could still pass the scenario.

**Passing minimum.**
None proposed for this target.
The local repair exam supplies no staging or CI comparison.
