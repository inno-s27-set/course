<!--
This file is generated. Do not edit it directly.
Edit wiki/backend.ncl or its imports instead.
Regenerate with build.py.
-->

# Debugging a backend request

## Pause a repeatable request

Use a private development instance.
A breakpoint can block other requests and cause timeouts.
Start one worker with automatic reload off so the process under the debugger handles the request.
Check the browser’s destination, the process listening there and its database connection.
If another copy normally serves that port, stop it before launching the debug instance.

Reproduce the symptom with fixed data.
Match the [browser request](browser.md) to a route and set a breakpoint just after decoding.
Repeat the action and check that the request stays pending while paused.
If the breakpoint never fires, verify the target build, route and worker before changing the code.

## Compare the caller and the rule

Predict the arguments and result before stepping into the function.
Select the caller’s frame in the call stack to inspect its local variables.
Compare them with the callee’s arguments, then follow the selected branch and inspect the return value.

> **Example.**
> A shipping rule receives weight 2 where the caller holds 2,000 grams.
> Check the expected unit before treating the change as a defect.
> A conditional breakpoint on the parcel ID skips unrelated loop iterations.

If the decoded value is wrong, compare it with the wire request.
If the arguments differ from the prediction, inspect the call site.
If the inputs agree, check the condition and calculation.
Resume execution and compare the returned value with the encoded response.
For a write, verify the outcome with a separate committed read.

An exception trace shows the chain of calls at failure.
Find the failing operation and check its inputs.
Repeat from the same fixture after a change.
On a shared deployment, compare the running revision and use [events from a fresh attempt](observability.md) instead of pausing the process.

<a id="python_debugger"></a>

## Python debugger

A Python debugger pauses a running program at breakpoints and lets the programmer step through code and inspect variables in each stack frame.

<a id="swagger_ui"></a>

## Swagger UI

Swagger UI turns an OpenAPI description into interactive API documentation.
It displays endpoints, parameters and response formats and can send requests to the API.

## FastAPI

FastAPI is a Python framework for building web APIs.
It maps HTTP requests to backend functions and uses type annotations to validate input.

## Worked examples

- [A greenhouse at 20 °F](examples/wrong_temperature.md)

[All concepts](README.md#concepts)
