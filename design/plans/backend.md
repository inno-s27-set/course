# Debugging the backend

Student reading and examples in [Debugging a backend request](../../wiki/backend.md).
Worked investigation in [A greenhouse at 20 °F](../../wiki/examples/wrong-temperature.md).

## Worked example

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
To verify the stored result separately, [look up both votes](plan/PLAN-07/brief.md#exlab-07ex-02) for poll 17 after the request completes.
Expect B for Ana and A for Ben.

[Week 6](plan/PLAN-06/README.md) checks a second vote request at a breakpoint.
[Week 7](../curriculum/week-7.md#finding-the-vote-handler) asks students to locate the write before offering trace hints.
The pilot uses the working application and local replays.
It provides no evidence of debugger use or patch application.

## Teaching notes

For the [Lecture Polls project](../course-decisions/cdr/evaluate-lecture-polls.md#teaching-project), follow the request that changes Ana’s vote from A to B.
Pause in the handler and check which poll, voter and choice reach the voting rule.

## Proposed local workflow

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
   Reuse the [week 5 request ID lookup](observability.md#introducing-openobserve) for the fresh staging request.

A breakpoint can delay other requests and cause timeouts.
Use a private development instance for stepping.
Keep attaching to an existing process and container debugging outside the proposed minimum.

## Candidate checks

- Apply — In a live lab check, pause a second request and show the relevant parameter and caller.
- Analyze — Given a stack trace and a matching log record, identify the failing operation and choose the next observation that would distinguish two explanations.
- Optional demonstration — In a loop processing votes, pause only when the current record has the target ID.
  Use an ordinary breakpoint when replaying a single request is sufficient.

Instructor references include [FastAPI debugging](https://fastapi.tiangolo.com/tutorial/debugging/) and [VS Code Python debugging](https://code.visualstudio.com/docs/python/debugging).

## Proposal — Locate a wrong choice in the voting rule

Retain the wrong-choice [branch diagnosis](../competencies/cmp/explain-transformation.md) separately from Week 6’s status decision.

Proposed exercise.
Predict the new choice and locate the first incorrect value for Ana.
Apply the supplied rule repair only if the branch explains the defect, then repeat from the same seed.

### Assume

Apply a supplied patch and verify its diff.

### Practise

Find the caller and inspect the arguments and return for one request.

### Required capabilities

Pause one repeatable request in caller and callee.
Inspect the frame, arguments, selected branch and result.
Reset the seed and repeat at the same stops after the supplied change.
The [local debugger setup](../delivery/full-pilot.md#local-debugging) also needs rehearsal.
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

### Constraints

Use one worker on a [student laptop](../constraints/con/personal-laptops.md) and a separate local fixture to avoid blocking staging.
