fun r => {
  title = "Debugging a backend request",
  sections = [
    {
      title = "Pause a repeatable request",
      body = m%"
        Use a private development instance. A breakpoint can block other requests and cause timeouts.
        Start one worker with automatic reload off so the process under the debugger handles the request.
        Check the browser’s destination, the process listening there and its database connection.
        If another copy normally serves that port, stop it before launching the debug instance.

        Reproduce the symptom with fixed data. Match the [browser request](browser.md) to a route
        and set a breakpoint just after decoding. Repeat the action and check that the request stays pending while paused.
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
      examples = [{body = "A shipping rule receives weight 2 where the caller holds 2,000 grams. Check the expected unit before treating the change as a defect. A conditional breakpoint on the parcel ID skips unrelated loop iterations."}],
      body = m%"
        If the decoded value is wrong, compare it with the wire request. If the arguments differ from the prediction,
        inspect the call site. If the inputs agree, check the condition and calculation.
        Resume execution and compare the returned value with the encoded response.
        For a write, verify the outcome with a separate committed read.

        An exception trace shows the chain of calls at failure. Find the failing operation and check its inputs.
        Repeat from the same fixture after a change. On a shared deployment, compare the running revision
        and use [events from a fresh attempt](observability.md) instead of pausing the process.
      "%,
    },
  ],
}
