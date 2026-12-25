let r = import "registry.ncl" in
{
  id = "TOPIC:backend",

  tools = {
    python_debugger = {
      id = "TOOL@TOPIC:backend//python_debugger",
      key = "python_debugger",
      kind = "tool",
      course_term = true,
      title = "Python debugger",
      definition = "A Python debugger pauses a running program at breakpoints and lets the programmer step through code and inspect variables in each stack frame.",
    },
    swagger_ui = {
      id = "TOOL@TOPIC:backend//swagger_ui",
      key = "swagger_ui",
      kind = "tool",
      course_term = true,
      title = "Swagger UI",
      definition = m%"
        Swagger UI turns an OpenAPI description into interactive API documentation.
        It displays endpoints, parameters and response formats and can send requests to the API.
      "%,
    },
    fastapi = {
      id = "TOOL@TOPIC:backend//fastapi",
      key = "fastapi",
      kind = "tool",
      course_term = true,
      title = "FastAPI",
      definition = m%"
        FastAPI is a Python framework for building web APIs.
        It maps HTTP requests to backend functions and uses type annotations to validate input.
      "%,
    },
  },

  article = {
    title = "Debugging a backend request",
    sections = [
      {
        title = "Pause a repeatable request",
        body = m%"
          Use a private development instance.
          A breakpoint can block other requests and cause timeouts.
          Start one worker with automatic reload off so the process under the debugger handles the request.
          Check the browser’s destination, the process listening there and its database connection.
          If another copy normally serves that port, stop it before launching the debug instance.

          Reproduce the symptom with fixed data.
          Match the [browser request](browser.md) to a route and set a breakpoint just after decoding.
          Repeat the action and check that the request stays pending while paused.
          If the breakpoint never fires, verify the target build, route and worker before changing the code.
        "%,
      },
      {
        title = "Compare the caller and the rule",
        introduction = m%"
          Predict the arguments and result before stepping into the function.
          Select the caller’s frame in the call stack to inspect its local variables.
          Compare them with the callee’s arguments, then follow the selected branch and inspect the return value.
        "%,
        examples = [
          {
            body = m%"
          A shipping rule receives weight 2 where the caller holds 2,000 grams.
          Check the expected unit before treating the change as a defect.
          A conditional breakpoint on the parcel ID skips unrelated loop iterations.
        "%
          }
        ],
        body = m%"
          If the decoded value is wrong, compare it with the wire request.
          If the arguments differ from the prediction, inspect the call site.
          If the inputs agree, check the condition and calculation.
          Resume execution and compare the returned value with the encoded response.
          For a write, verify the outcome with a separate committed read.

          An exception trace shows the chain of calls at failure.
          Find the failing operation and check its inputs.
          Repeat from the same fixture after a change.
          On a shared deployment, compare the running revision and use [events from a fresh attempt](observability.md) instead of pausing the process.
        "%,
      },
      tools.python_debugger,
      tools.swagger_ui,
      tools.fastapi,
    ],
  },
}
