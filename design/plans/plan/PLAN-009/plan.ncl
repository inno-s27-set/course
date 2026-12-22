{
  key = "telemetry",
  status = "draft",
  title = "Poll results time out on staging",
  notes = "../topics/observability",
  swp = "Customer trial support",
  requires = ["staging", "handler", "quality"],
  level = "Evaluate",
  check = "Show matching events for a fresh request, explain the deduplicated failure count and justify the performance verdict using the tested workload, timing boundary and all attempts, including failures.",
  limit = "Use staff instrumentation and seeded activity. Defer alert configuration, tracing setup and load generation.",
  lecture = {
    minutes = 90,
    focus = "A dashboard summarizes frequency but can obscure repeated events for one request. Compare the underlying logs and a trace of one attempt.",
  },
  software_requirements = [
    "Serve a known closed poll under a repeatable workload. Record request IDs before dispatch and expose events, dashboard filters and dispatch times. Include timeouts in the report so students can evaluate the target without building a load generator.",
  ],
  lab = {
    minutes = 180,
    routine = true,
    tasks = [
      [35, "Request the same closed poll twice. Match the successful response to OpenObserve. For the timeout, use the request ID recorded by the supplied client before dispatch to look for matching events"],
      [40, "Align dashboard filters and compare failed requests with error records"],
      [25, "Set the request interval to 100 ms in the supplied example and check the recorded dispatches against it. Judge the closed-poll results report against the 99% target. Check the timing boundary and account for failed attempts"],
    ],
  },
}
