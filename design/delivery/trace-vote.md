# Trace a vote from the browser to the results page

Use these Lecture Polls cases to rehearse investigations and prepare fixtures.
Check the [weekly plans](../plans/README.md) for scheduled operations and individual checks.
Proposals and changed cases here carry no additional teaching time or assessment credit.

- [Check who can close the poll](#check-who-can-close-the-poll)
- [Compare the response with the rendered page](#compare-the-response-with-the-rendered-page)
- [Step through the voting rule](#step-through-the-voting-rule)
- [Find the changed row and explain both counts](#find-the-changed-row-and-explain-both-counts)
- [Find the first wrong value on the return path](#find-the-first-wrong-value-on-the-return-path)

## Check who can close the poll

Student reading and examples in [Who can change a resource?](../../wiki/access.md).
Worked investigation in [A fast download with the wrong file](../../wiki/examples/wrong-file.md).

### Worked example — Check who can close the poll

In [the ownership check](#proposal--verify-who-can-close-a-poll), Jo owns open poll 17.
Kim also teaches but does not own it.
Use only the supplied practice instance and disposable accounts.
In separate browser profiles, confirm the active identities of Jo, Kim and Ana.
Before either teacher acts, check that poll 17 is open, that Jo owns it and that Ana’s saved choice for this poll is A.
Predict the outcome before each action.
Record the method, target, status and relevant response fields without credentials.
Interpret responses using the supplied contract.

1. Kim asks to close poll 17.
   Expect a permission denial.
   Refresh the authoritative poll state in Jo’s session and verify it is still open.
2. Have Ana change A to B.
   Confirm acceptance and read back B for Ana and poll 17.
   A denial message alone could hide a state change.
3. With the poll still open, Jo sends the same close action.
   Expect success and a fresh closed state.
   Ana’s attempt to switch back must now fail.
   Verify B remains her latest choice.

What if Kim’s session expired?
A missing-session response leaves the ownership rule untested.
Restore Kim’s session and recheck the starting state before repeating.
If the poll closed despite the missing session, record that failure before resetting the fixture.
A hidden close button alone tells us nothing about enforcement by the server.

[Week 5](../plans/plan/PLAN-05/README.md) distinguishes a missing session from denial of permission to close a poll.

Integrate two cases into deployment, architecture and observability.
The university offers an optional security specialization later in the degree.
SET has no security track and cannot assume that students will take the specialization.
The following cases focus on decisions students will face when operating the supplied system.

### Two operating scenarios

- In SET, each student operates an individual instance.
  Use separate seeded identities to compare the owner and another teacher.
- For a shared lecture, many voters may switch just before closing.
  Enrollment alone gives no peak concurrency or acceptable wait time.
  A successful individual lab deployment provides no evidence of capacity at that scale.

### Deployment and secrets

The project uses a `.env` file for simplicity.
It is easy to configure on a single VM.
Anyone able to read that file can obtain the values it contains.
A Git ignore rule does not restrict access on the VM.

Use dummy values to distinguish the committed example from the local file.
Ask students which copies of a credential might be exposed by a shared screenshot, a Git commit or access to the staging account.
Students should explain the exposure and recognize when a credential must be replaced.

### Individual quiz

Ana’s account sends a change at 10:00.
The service stops responding at 10:01.
The logs contain no completion event for that request.
Which claims does the evidence support?

The records establish the account and sequence of events.
The cause of the outage, the person at the keyboard and the fate of the write remain uncertain.
Check the stored choice, concurrent requests and service exit reason.

### Authentication and authorization

The proposed lab uses cookie-based sessions.
The proposed implementation keeps session state on the server and sends the browser an opaque session ID.
Students inspect synthetic examples without sharing cookie values.
Compare a missing session with a signed-in teacher who lacks permission.

Lecture comparison — a cookie transports a value and a JWT represents claims.
A cookie can carry either a session identifier or a JWT.
Compare server-side session invalidation with the ability of independent services to validate signed access tokens locally.
Include a revoked role as the example of a claim that can become stale.
Students need no token implementation exercise.

Staging uses HTTP at the VM IP address and port.
Use synthetic data and disposable credentials unique to the lab.
Explain that anyone able to observe the traffic could capture session cookies.
A browser will not send a Secure cookie over plain HTTP to a non-loopback VM address.

### Why staging uses Caddy as a reverse proxy

Caddy can serve a VM IP over HTTPS using an internal certificate authority.
The browser on the laptop must trust the issuer and the certificate must cover the address students use.
A port-only HTTP site does not enable this automatically.
Students reach VMs through the university network.
The course controls neither DNS nor the university CA.
A private network alone provides no guarantee of transport confidentiality.
Keep any persistent TLS identity outside disposable lab volumes.
Avoid asking students to trust a root controlled by a disposable student VM system-wide.
See [Caddy automatic HTTPS](https://caddyserver.com/docs/automatic-https).

Use Caddy to route frontend, API and Swagger requests over HTTP on the university network.
This is a sandbox simplification.
Revisit HTTPS before using real accounts or student data.
See [staging access paths](../delivery/verify-release.md#staging-access-paths).

### Proposal — Verify who can close a poll

Retain for [access verification](../competencies/cmp/verify-access-rule.md).
Two signed-in teachers leave the missing-session case open.

Proposed exercise.
Compare two authenticated teachers on the same open poll and demonstrate what a voter can do after each attempt.

#### Practise

Use [authorization](../../wiki/access.md#authorization) to predict each result.
Send the supplied requests and show state before and after each action.

#### Required capabilities

Verify two teachers’ identities and poll ownership.
After the non-owner’s denied close, accept a separate voter’s change.
After the owner closes, reject another change.
Read back poll state and the voter’s latest choice after each step, distinguishing absence from failed access.
Verify [session isolation](../delivery/full-pilot.md#account-separation).
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

#### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.

## Compare the response with the rendered page

Student reading and examples in [Inspecting a web page](../../wiki/browser.md).
Worked investigation in [A greenhouse at 20 °F](../../wiki/examples/wrong-temperature.md).

### Worked example — Compare the response with the rendered page

In [the browser comparison](#compare-the-vote-exchange-with-the-results-page), predict what Ana should see after the owner closes poll 17.
Ana and Ben are the only voters.
Both chose A, then Ana switched to B while voting was open.
With no further changes, expect A = 1 and B = 1.

Use the Network panel and separate teacher and student sessions.
These example response fields are proposed.
Keep the same build and poll throughout.

1. In Ana’s session, capture the vote request for poll 17 with choice B and a response acknowledging B.
   A successful status alone leaves the choice unknown.
2. Have the owner close voting.
   Refresh Ana’s results page and isolate the fresh results response for poll 17.
   Check that the browser fetched it and no later update replaced it.
3. Suppose the response contains A = 1, B = 1 but the settled page shows A = 2, B = 0.
   The first observed disagreement is between received data and display.
   Record the response and screen together.
   Receiving the response does not prove that the page used it.
   These observations leave the faulty expression and stored choices unknown.

What if the fresh response itself says A = 2, B = 0 and the page agrees?
The discrepancy is already present in the response.
Check [stored choices](../delivery/trace-vote.md#find-the-changed-row-and-explain-both-counts) and the counting path before blaming rendering.

[Week 7](../plans/plan/PLAN-07/README.md#teaching-links) already guides page checks, including the sampled repeat demonstration.
The walkthrough also compares the stored choices with the result returned after closing.

### Teaching notes

Use the browser to establish what the user saw, what the page requested and what it received.
Leave JavaScript breakpoints, tracing framework state and locating frontend components outside the assessed scope.
A student can identify a likely client-side problem without locating the faulty expression.

### Browser automation in the existing end-to-end exercise

Introduce Playwright and Selenium WebDriver as examples of tools that automate browser interactions.
Use a supplied test for the final poll tally.
Compare the repeatability of the automated journey with the flexibility of an exploratory inspection.
Students do not need to write browser tests or learn two tools.

Proposed demonstration if using Playwright — open a recorded trace at a failed count assertion.
Match the DOM snapshot and the corresponding API response for the same poll.
If the response contains 1/1 and the page shows 2/0, investigate whether the page used that response before blaming a backend calculation.
A quiz can supply a snapshot and response and ask which conclusions follow.
Keep cross-browser execution illustrative.

Instructor references include the [Playwright trace viewer](https://playwright.dev/docs/trace-viewer-intro) and [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/).

### Compare the vote exchange with the results page

The browser comparison is part of the scheduled trace.
Count its minutes only once.

Use the existing page check when rehearsing the full trace.
[ACT@LAB-07//EX-02//page](../plans/plan/PLAN-07/README.md#instructor-guide) now covers this comparison in Lab 07.
Keep the poll, voter and build fixed for the comparison.
Record Ana’s change while voting is open and compare the fresh results response with the page after closure.
Identify the first observed discrepancy.

#### Practise

Check the page and match each exchange to its session, action and poll.

#### Required capabilities

Supply separate seeded voter and owner sessions and the response contract.
Capture the change acknowledgement, close as owner and reload as voter.
Match the fresh tally payload and settled page to the same poll.
Check the [pilot assessment](../delivery/full-pilot.md) and rehearse on the [student setup](../delivery/full-pilot.md#browser-investigation) before scheduling.

#### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.

## Step through the voting rule

Student reading and examples in [Debugging a backend request](../../wiki/backend.md).
Worked investigation in [A greenhouse at 20 °F](../../wiki/examples/wrong-temperature.md).

### Worked example — Step through the voting rule

For [the branch diagnosis](#proposal--locate-a-wrong-choice-in-the-voting-rule), start with Ana and Ben on A in open poll 17.
Ana selects B.
Before stepping into the voting rule, predict its inputs and return value.
In this proposed implementation the rule takes the current choice and returns the replacement.

| Stop                   | Expected observation                                                   |
| ---------------------- | ---------------------------------------------------------------------- |
| Handler after decoding | Poll 17, authenticated Ana, requested B                                |
| Rule entry             | Same poll and voter, current A, requested B, handler in the call stack |
| Rule exit              | Return B for Ana.                                                      |

Suppose the rule returns A.
If all inputs match and the branch keeps the old choice whenever a vote exists, the branch violates the latest-choice rule.
If the handler sees B but passes A, inspect the caller’s argument instead.
What if the handler already sees A?
Compare the captured request with the decoded value before changing the rule.
A return value alone leaves the committed write unresolved.
To verify the stored result separately, [look up both votes](../plans/plan/PLAN-07/brief.md#exlab-07ex-02) for poll 17 after the request completes.
Expect B for Ana and A for Ben.

[Week 6](../plans/plan/PLAN-06/README.md) checks a second vote request at a breakpoint.
[Week 7](../curriculum/week-7.md#finding-the-vote-handler) asks students to locate the write before offering trace hints.
The pilot uses the working application and local replays.
It provides no evidence of debugger use or patch application.

### Teaching notes

For the [Lecture Polls project](../course-decisions/cdr/evaluate-lecture-polls.md#teaching-project), follow the request that changes Ana’s vote from A to B.
Pause in the handler and check which poll, voter and choice reach the voting rule.

### Proposed local workflow

Provide a VS Code launch configuration that starts the development FastAPI service through Uvicorn on the laptop with one worker and automatic reload disabled.
Keep dependencies such as PostgreSQL running through Compose.
Ensure the normal backend container is stopped, the local process can reach the development database and the browser targets the debug instance.
Test this arrangement once the application layout is known.

1. Reproduce an incorrect count and identify the poll ID in the browser request.
2. Set a breakpoint in the corresponding handler and repeat the request.
   Observe the pending request while execution is paused.
3. Inspect the ID, step into the counting service and compare the returned rows with the computed result.
   Ask which observation explains the wrong tally.
4. Resume execution and compare the response with the value inspected in the debugger.
5. Locate the corresponding log entry and repeat the investigation on staging using logs in OpenObserve.
   Reuse the [week 5 request ID lookup](../delivery/evaluate-evidence.md#introducing-openobserve) for the fresh staging request.

A breakpoint can delay other requests and cause timeouts.
Use a private development instance for stepping.
Keep attaching to an existing process and container debugging outside the proposed minimum.

### Candidate checks

- Apply — In a live lab check, pause a second request and show the relevant parameter and caller.
- Analyze — Given a stack trace and a matching log record, identify the failing operation and choose the next observation that would distinguish two explanations.
- Optional demonstration — In a loop processing votes, pause only when the current record has the target ID.
  Use an ordinary breakpoint when replaying a single request is sufficient.

Instructor references include [FastAPI debugging](https://fastapi.tiangolo.com/tutorial/debugging/) and [VS Code Python debugging](https://code.visualstudio.com/docs/python/debugging).

### Proposal — Locate a wrong choice in the voting rule

Retain the wrong-choice [branch diagnosis](../competencies/cmp/explain-transformation.md) separately from Week 6’s status decision.

Proposed exercise.
Predict the new choice and locate the first incorrect value for Ana.
Apply the supplied rule repair only if the branch explains the defect, then repeat from the same seed.

#### Assume

Apply a supplied patch and verify its diff.

#### Practise

Find the caller and inspect the arguments and return for one request.

#### Required capabilities

Pause one repeatable request in caller and callee.
Inspect the frame, arguments, selected branch and result.
Reset the seed and repeat at the same stops after the supplied change.
The [local debugger setup](../delivery/full-pilot.md#local-debugging) also needs rehearsal.
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

#### Constraints

Use one worker on a [student laptop](../constraints/con/personal-laptops.md) and a separate local fixture to avoid blocking staging.

## Find the changed row and explain both counts

Student reading and examples in [Identifying rows and tracking changes](../../wiki/database.md).
Worked investigation in [A meal change with the right total](../../wiki/examples/meal-counts.md).

### Worked example — Find the changed row and explain both counts

Before [Lab 07 exercise 2](../plans/plan/PLAN-07/brief.md#exlab-07ex-02), predict both counts for poll 17.
Ana and Ben start on A.
When Ana changes to B, A should fall from two to one and B should rise from zero to one.

Use a proposed read-only view with one current choice per poll and voter.
With other writes paused, refresh the rows in a separate session after the change commits.

| Poll | Voter ID | Before | After |
| ---- | -------- | ------ | ----- |
| 17   | Ana      | A      | B     |
| 17   | Ben      | A      | A     |
| 18   | Ana      | A      | A     |

Run the supplied lookup before and after.
Group the returned rows by choice, counting an absent choice as zero.

```sql
SELECT voter_id, choice FROM current_votes WHERE poll_id = 17 ORDER BY voter_id;
```

Repeat the lookup with `poll_id = 18` before and after the switch.
Verify that Ana still has A there.
Keep this control row out of both poll 17 counts.

Ben accounts for the remaining A.
Ana contributes only B.
Omitting the poll filter would add an unrelated A.
What if the table retains every change?
Use the documented latest accepted version per poll and voter before grouping.
Without a reliable order, ask for a current-state view.
Counting distinct voters within each historical choice would count Ana twice.

See the [Week 7 walkthrough](../plans/plan/PLAN-07/README.md#teaching-links) for the corresponding activities.

### What does running a SQL script demonstrate?

Apply the [competency inclusion rules](../competencies/README.md#when-to-add-a-competency) to the decision left to the student.

- **Follow instructions.**
  Run a supplied script against the specified database and show its output.
  Record execution as practice, even if the student needed no help.
- **Inspect stored state ([CMP:inspect-stored-state](../competencies/cmp/inspect-stored-state.md)).**
  Supply a read-only lookup for another voter.
  Ask whether Ana’s switch persisted.
  The student chooses the poll and voter, adapts the filters and shows A before the switch and B afterward.
  A successful query for Ben leaves the question open.
- **Diagnose a discrepancy ([CMP:diagnose-discrepancy](../competencies/cmp/diagnose-discrepancy.md)).**
  If the display still credits Ana with A, the stored B weighs against a lost write.
  Ask the student to distinguish a stale read from a counting error by following the value into and out of the function that counts votes.
  The row alone cannot identify the fault.

The [exam pilot](../assessment/assessment.md#individual-evidence-in-the-exam-pilot) permits other evidence sources.
To assess CMP:inspect-stored-state for everyone, each variant would need a storage question and a marker would need to check each student’s selection, observations and interpretation.
The current pilot reserves no time for that additional requirement.

### Teaching assumptions

The in-depth database course comes in the spring of year two.
Assume no prior SQL experience.
Use the supplied schema, queries, migrations and seed data.
ORM-specific tracing depends on the implementation and remains open.

Join voter IDs to the supplied account table to display names.
Ask which key distinguishes two people with the same name.
After filtering, compare SQL with the read-only replay.
Keep the poll fixed while grouping by choice.

The [history join](../curriculum/weeks.md#optional-history-join) is optional.
In the full pilot, require students to run and interpret a supplied join.
If timing requires supplying the joined rows, record only interpretation as practised.
Writing a join independently and repairing an incorrect join are outside the required scope.

### Week 7 paper walkthrough

These are planning estimates for a prepared first-year student, with no measured timings yet.
Follow the [instructor guide](../plans/plan/PLAN-07/README.md#instructor-guide) for nine timed activities.
The working trace uses 45 minutes.
The read-only replay and candidate comparison use 30 and 25 minutes respectively.
Record setup time separately, then measure each reset and the help needed to complete each activity.
Save the unaided prediction, filters and last step before giving a hint.

#### Provisional outcomes after the walkthrough

Use the [weekly learning outcomes](../plans/plan/PLAN-07/README.md#weekly-learning-outcomes) to plan the pilot.
Review [assessment coverage](../plans/plan/PLAN-07/README.md#assessment-coverage) before drawing conclusions from a passing API case.
Record any guidance during the pilot and measure TA observation time separately.
Revisit the criteria and timing after observing a first-year student.

#### Week 7 live pilot prerequisites

Use the [Lab 07 brief](../plans/plan/PLAN-07/brief.md) to check the working trace and both local replays.
Record any mismatch against the pinned exercise and repeat with a fresh fixture.

The following prerequisites belong to the [unscheduled sequential repair proposal](#proposal--separate-a-poll-filter-fault-from-a-tally-fault).
Prepare two seeded polls, separate voter and owner sessions, a current votes view and a reproducible switch.
Provide pgAdmin, a local debugger and staging events with request IDs.
Supply independent filter and tally patches, tests, published API cases and resets for both open and closed states.

Confirm the working revision passes the published cases before introducing the two teaching faults in the lab copy.
Run the faulty build, each repair alone and both together against the same cases.
Then have a first-year student follow the two repairs in sequence on the lab VM.
Measure time and staff help, including recovery from a failed step.
An instructor dry run can check the instructions and fixtures before the student trial.
Record official submission time only once the checker is available.

### Candidate extension — Check a stated rule against stored records

> **Example — Lecture Polls.**
> Suppose the lab requires a closing time for every closed poll.
> An open poll and a closed poll both lack that value.
> Only the closed poll violates the rule.
> The records establish an inconsistency.
> Inspect the write path to explain its cause.
> By contrast, correctly stored choices A and B can still produce a faulty tally of 2/0.

### Proposal — Separate a poll filter fault from a tally fault

Retain the [sequential diagnosis](../competencies/cmp/diagnose-discrepancy.md) pending separate patch, deployment and reset evidence.

Unscheduled Lab 07 draft.
See the [pilot gaps](../curriculum/week-7.md#what-the-pilot-leaves-open) before implementing the sequential repairs.

#### Starting situation

Two voters chose A and one switched to B.
The same voter has an A in another poll.
The closed target poll reports three A and zero B.
Each voter’s latest choice counts once per poll.

#### Goal

Find where the extra row enters the result and where a correct choice is credited to the wrong option.
Verify each repair separately.

#### Decisions

Which returned row violates the requested scope?
Once the total is right, what observation would distinguish a lost choice from a calculation error?
Predict both counts before stepping through the calculation.
Decide whether the running revision matches the one tested.

#### Observable result

Match the request to the foreign row and the missing predicate.
After the filter repair, show only A and B as inputs but 2/0 as output.
Identify the increment that credits B to A.
After the tally repair, repeat the switch from a fresh seed and show 1/1 with the other poll still at 1/0.

#### Assume

Students can apply a supplied patch, inspect its diff and read current choices by poll and voter.

#### Practise

Match the request to an event and find the query.
Compare grouped rows with the calculation.
Run the supplied tests and verify each deployment.

#### Required capabilities

- Match each fresh request to a distinct event and the poll IDs and choices returned by the repository.
- Reset two voters and a second poll sharing one voter.
  After a switch, check one current choice per voter and the unchanged control poll in a separate read-only session.
- Repeat the same local input before and after each patch.
  Inspect the caller, arguments, branch and returned counts.
- Advance the checkout alone and verify the old build still serves requests.
  Check the new running ID after each deployment.

#### Constraints

Fit the [investigation budget](../constraints/con/investigation-time.md) by supplying the seed, tests and two separate patches.
Keep breakpoints local so staging stays available.

#### Changed case

The page still shows 3/0 after the filter test passes.
Compare the running revision and a fresh event with the tested build before deciding whether to revisit the query.

## Find the first wrong value on the return path

Student reading and examples in [Client-server architecture](../../wiki/architecture.md).
Worked investigation in [A greenhouse at 20 °F](../../wiki/examples/wrong-temperature.md).

### Worked example — Find the first wrong value on the return path

Use this proposed diagram for [the boundary trace](#proposal--locate-the-first-wrong-result-on-a-request-path).
Assume the owner can read results after closure.
The pilot specifies student visibility and leaves this teacher view to be verified.
Arrows show calls.
Results travel back along the same path.
The three middle components share one backend process.

```text
Teacher browser ──HTTP──▶ Handler ──call──▶ Counting service ──call──▶ Repository ──SQL──▶ Database
   render                 encode              tally choices             select rows        store votes
```

Only Ana and Ben voted in poll 17.
Both started on A and Ana switched to B before closure.
Predict what crosses each boundary when the teacher refreshes.
Follow one isolated request on the same local build with a fixed fixture.
Locate the handler from the requested route and step through its calls.

| Observation on the return path       | Expected     | Example trace |
| ------------------------------------ | ------------ | ------------- |
| Current rows returned to the service | Ana B, Ben A | Ana B, Ben A  |
| Service result at the handler        | A = 1, B = 1 | A = 1, B = 1  |
| Encoded handler body for poll 17     | A = 1, B = 1 | A = 2, B = 0  |
| Fresh HTTP body and settled page     | A = 1, B = 1 | A = 2, B = 0  |

The first disagreement lies between the handler receiving the correct pair and producing its body.
Inspect the response mapping.
The trace narrows the search without identifying a particular line.
What if the handler receives A = 2, B = 0 despite correct repository rows?
Follow the service calculation from those rows to its return value.

[Week 7](../plans/plan/PLAN-07/README.md#teaching-links) shares page inspection, source navigation and debugger practice across topics.
Its voting walkthrough leaves the proposed diagram interpretation unassessed.

### Teaching notes

Course staff provide and maintain the diagrams and requirements.
Students use them to investigate a running system.
Independent architecture audits, documentation maintenance and designing a new architecture are outside SET.

### Check code navigation on a second route

Ask the student to find the handler and show where it delegates the decision.
Measure TA time before committing to this format.
A quiz about where to look gives limited evidence that a student can navigate a running system.

### Quiz variant on a bypassed API

Supply a diagram specifying that all vote changes go through the API.
The question explicitly states that a faulty build sends a request from the browser directly to the storage service.
Ask which documented interaction rule the trace violates.
Credit recognition of the bypass.
Students need neither audit the repository nor correct the diagram.

### Quiz variant on conflicting requirements

The following rules are illustrative and local to this question.

- R1 — Only the owner may close a poll.
- Proposed R2 — Any teacher may close any open poll.

Jo owns an open poll.
Kim is another teacher.
Can R2 be added while keeping R1 unchanged?

1. Yes, because the teacher is authenticated.
2. Yes, because the newer proposal automatically supersedes R1.
3. No, because R1 forbids Kim to close Jo’s poll and R2 permits it.
4. No, because accepted requirements can never change.

Credit option 3.
A team could negotiate a revision to R1 before accepting R2.
The item assesses recognition of a contradiction under given rules.
It leaves the policy decision to stakeholders.

### Proposal — Locate the first wrong result on a request path

Retain the [boundary trace](../competencies/cmp/trace-behavior.md) for a response mapping defect.
The Lab 07 tally replay ends before encoding.

Proposed exercise.
Follow the [supplied diagram](#find-the-first-wrong-value-on-the-return-path) in both directions.
Identify two adjacent observations that bracket the first wrong value.

#### Practise

Check the page, locate the call and inspect values across the return path.

#### Required capabilities

Trace one isolated owner request for a closed poll through returned rows, computed counts, encoded body and settled page.
Inspect caller, arguments, branch and result.
Restore the seed and repeat at the same stops with only a response mapping defect.
The body changes while computed counts stay fixed.
Rehearse [the complete trace](../delivery/full-pilot.md#results-trace).
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

#### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.
