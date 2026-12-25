let r = import "registry.ncl" in
{
  id = "TOPIC:observability",

  tools = {
    openobserve = {
      id = "TOOL@TOPIC:observability//openobserve",
      key = "openobserve",
      kind = "tool",
      course_term = true,
      title = "OpenObserve",
      definition = m%"
        OpenObserve is an observability platform that collects and searches logs, metrics and traces.
        A request ID can connect log entries from several services.
      "%,
    },
  },

  article = {
    title = "Following requests through telemetry",
    sections = [
      {
        title = "Find one attempt",
        introduction = m%"
          A structured log records an event in named fields.
          Find the statement that emits it.
          Check which process wrote it, what its severity means and whether it runs before or after the operation.
          A collector can forward process logs into a searchable stream in a viewer such as OpenObserve.

          Select the deployment, stream and time window.
          Filter by a request ID shared by the client and server.
          Compare a successful attempt with a failing one on the same build and find the earliest event where they differ.
        "%,
        examples = [
          {
            body = m%"
          Two requests hit the same route in one second.
          Only one has ID `p9`.
          Its handler entry establishes arrival.
          A later rollback could still prevent a stored change.
        "%
          }
        ],
        body = m%"
          A timeout can leave the client without response headers.
          If supported, record a distinct ID before sending each attempt and have the service log it on receipt.
          Without a common ID, repeat in isolation.
          Before interpreting a missing event, check the clock, filters, logging configuration and ingestion delay.
          Compare the process output with the viewer to isolate collection problems.
        "%,
      },
      {
        title = "Choose the evidence for the question",
        introduction = m%"
          A metric summarizes a measurement over time.
          A dashboard can also calculate counts directly from logs.
          Check the filters, period and unit being counted before interpreting a spike.
          An alert draws attention to a condition that warrants investigation.
        "%,
        examples = [
          {
            body = m%"
          One failed attempt logs an error in a repository and another in its handler.
          Counting error records yields two.
          Count distinct attempt IDs with a failed final outcome to measure failed attempts.
        "%
          }
        ],
        body = m%"
          For one slow operation, inspect a trace.
          Its spans record timed operations and their relationships.
          A handler span can contain a database call in the same request.
          Adding their durations would count that interval twice.
          A distributed trace follows work across service processes.
          Compare the [timing boundaries](testing.md#measurement_boundary) before attributing a gap between client and server times to any one component.
        "%,
      },
      tools.openobserve,
    ],
  },
}
