# Debugging the backend

## Members

- [OP-003 · Pause at a breakpoint and inspect a value](../operations/op/OP-003.md)
- [OP-007 · Find a call in source code](../operations/op/OP-007.md)
- [OP-010 · Apply a supplied patch](../operations/op/OP-010.md)

## Worked example

For [EX-005](../exercises/ex/EX-005.md), start with Ana and Ben on A in open poll 17.
Ana selects B. Before stepping into the voting rule, predict its inputs and return value.
In this proposed implementation the rule takes the current choice and returns the replacement.

| Stop | Expected observation |
| --- | --- |
| Handler after decoding | Poll 17, authenticated Ana, requested B |
| Rule entry | Same poll and voter, current A, requested B, handler in the call stack |
| Rule exit | Return B for Ana. |

Suppose the rule returns A. If all inputs match and the branch keeps the old choice whenever a vote exists, the branch violates the latest-choice rule.
If the handler sees B but passes A, inspect the caller’s argument instead.
What if the handler already sees A? Compare the captured request with the decoded value before changing the rule.
A return value alone leaves the committed write unresolved.
To verify the stored result separately, [look up both votes](../capabilities/cap/CAP-001.md) for poll 17 after the request completes. Expect B for Ana and A for Ben.

[Week 6](../weeks/WEEK-06/README.md) checks a second submission at a breakpoint.
[Week 7](../weeks/WEEK-07/README.md#teaching-links) guides the source search and debugger comparison.
Applying supplied patches is assumed there, as in the Week 3 repair and Week 4 retest. Neither a passing test nor an applied patch shows that a student inspected a runtime value.

## Earlier teaching material

For the [Lecture Polls project](../course-decisions/cdr/CDR-002.md#teaching-project), follow the request that changes Ana’s vote from A to B.
Pause in the handler and check which poll, voter and choice reach the voting rule.

[Run a Python program](../operations/op/OP-002.md) or [inspect a value at a breakpoint](../operations/op/OP-003.md).

[Find a call in source code](../operations/op/OP-007.md) and [apply a supplied patch](../operations/op/OP-010.md).

> The examples below come from the earlier submission-based labs.

## Proposed local workflow

Provide a VS Code launch configuration that starts the development FastAPI service through Uvicorn on the laptop with one worker and automatic reload disabled.
Keep dependencies such as PostgreSQL running through Compose.
Ensure the normal backend container is stopped, the local process can reach the development database and the browser targets the debug instance.
Test this arrangement once the application layout is known.

1. Reproduce an incorrect count and identify the exercise ID in the browser request.
2. Set a breakpoint in the corresponding handler and repeat the request.
   Observe the pending request while execution is paused.
3. Inspect the ID, step into the counting service and compare the returned rows with the computed result.
   Ask which observation explains the excess count.
4. Resume execution and compare the response with the value inspected in the debugger.
5. Locate the corresponding log entry and repeat the investigation on staging using logs in OpenObserve.
   Reuse the [week 5 request ID lookup](observability.md#introducing-openobserve) for the fresh staging request.

A breakpoint can delay other requests and cause timeouts.
Use a private development instance for stepping.
Keep attaching to an existing process and container debugging outside the proposed minimum.

## Candidate checks

- Apply — In a live lab check, pause a second request and show the relevant parameter and caller.
- Analyze — Given a stack trace and a matching log record, identify the failing operation and choose the next observation that would distinguish two explanations.
- Optional demonstration — In a loop processing submissions, pause only when the current record has the target ID.
  Use an ordinary breakpoint when replaying a single request is sufficient.

Instructor references include [FastAPI debugging](https://fastapi.tiangolo.com/tutorial/debugging/) and [VS Code Python debugging](https://code.visualstudio.com/docs/python/debugging).
