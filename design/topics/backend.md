# Debugging the backend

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
