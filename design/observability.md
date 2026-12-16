# Observability in a modular monolith

Debugging Gym has a modular FastAPI backend.
A call between modules can occur inside one process.
Draw process boundaries explicitly so students can distinguish a module call from a network request.

Course staff implement instrumentation in Debugging Gym and supply telemetry configuration, example queries and dashboard configuration.
Show one instrumented operation in the source and its corresponding event in OpenObserve.
Students only need to recognize where the observation came from.
Students use OpenObserve to investigate staging behavior.
Importing a dashboard is an optional setup exercise.
Introduce the purpose of alerts in lecture only.

## Proposed lecture boundary

Use one slow submission to contrast three questions.
How often are submissions slow?
Which events were recorded for this attempt?
Where did this request spend its time?

Show an aggregate measurement, structured log entries and a small illustrative timeline of the handler and database call.
Explain that a dashboard can compute counts from logs.
It does not require a separate metrics pipeline.
A trace can include operations within one process and extend across services.
Mention distributed tracing as an extension when the same request crosses independently running services.
See [OpenTelemetry's trace concepts](https://opentelemetry.io/docs/concepts/signals/traces/).
Leave trace propagation and instrumentation setup outside the proposed practical scope.

## Proposed lab and individual evidence

Prerequisite for the example — provide a request ID visible in the response and structured logs, plus seeded activity and a known failing case.
Verify that the staging clock, query time window and ingestion delay permit a repeatable check.

| Outcome | Bloom level | Practice | Individual check |
| --- | --- | --- | --- |
| Interpret structured fields, severity and request identifiers | Understand | Relate an event to the logging statement in the supplied backend. | Identify what the event establishes and which fact is missing. |
| Retrieve events for one request | Apply | Trigger the symptom, find its ID and adapt a supplied OpenObserve query to isolate matching records. | Show the matching response and log record for a fresh request. |
| Explain an observed failure using recorded evidence | Analyze | Compare a successful and failed attempt within the same interval. | Given interleaved events, select the earliest supported discrepancy and a useful next check. |
| Interpret a dashboard | Analyze | Compare the displayed failure count with underlying records for the same filters and period. | Given two error records for one request, explain why counting error records may overstate failed requests. |

### Guidance in week 9

In the first request comparison, guide students through selecting the staging stream, setting the time range and filtering by the successful request’s ID.
Include the query in the guide and show how to match the result to the response.

For the second request, give only the symptom and the question.
The submission stays in Checking.
Which observation first distinguishes this attempt from the successful one, and what would you check next?

If the evidence suggests a stale deployment or stopped service, expect students to choose and perform the relevant Git or Docker checks using earlier practice.
Offer the following observations as optional hints in the task guide.

A missing record alone cannot establish that an operation never occurred.
Ask students to check the environment, filters, time range and whether the application emits the event.
