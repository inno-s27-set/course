# Observability in a modular monolith

Student reading and examples in [Following requests through telemetry](../../wiki/observability.md).
Worked investigation in [A greenhouse at 20 °F](../../wiki/examples/wrong-temperature.md).

## Worked example

In [the request trace](#proposal--correlate-a-changed-vote-with-a-handler-event), Ana and Ben both chose A in poll 17.
Predict the result when Ana switches to B.
Each choice should now have one vote.
Suppose two successful vote requests reach the same path in the same second.
Ana’s browser shows poll 17, choice B and response request ID `r8`.
The application records handler entry for `r7` and `r8`.
Which event belongs to her change?

Match `r8` in the same deployment.
The handler saw that request.
It could still roll back.
With other writes paused, compare committed reads from a separate database session before and after the request.
For poll 17, Ana’s current choice should move from A to B while Ben’s stays A.
This establishes the stored change at read time.
Survival across replacement needs a [separate test](plan/PLAN-03/brief.md#exlab-03ex-03).

What if neither response carries an ID?
Time, path and status leave the two events ambiguous.
Repeat in isolation or obtain a shared identifier before attributing either event.

[Week 4](plan/PLAN-04/README.md#instructor-guide) practises only the isolated, read-only version in [the staging investigation](plan/PLAN-04/brief.md#exlab-04ex-02).
The guided probe and retest share [`OUT@PLAN-04//locate-failed-hop`](plan/PLAN-04/outcomes.ncl) and its route demonstration with Networking.
They establish application reachability.
The vote investigation remains a proposal.

## Teaching notes

For the [Lecture Polls project](../course-decisions/cdr/evaluate-lecture-polls.md#teaching-project), match the browser request for a changed vote to a server event for the same request.
Ask what additional evidence would show that the change persisted.

Assume a modular FastAPI backend for this lab.
A call between modules can occur inside one process.
Draw process boundaries explicitly so students can distinguish a module call from a network request.

Course staff implement instrumentation in the Lecture Polls lab build and supply telemetry configuration, example queries and dashboard configuration.
Show one instrumented operation in the source and its corresponding event in OpenObserve.
Students only need to recognize where the observation came from.
Students use OpenObserve to investigate staging behavior.
Importing a dashboard is an optional setup exercise.
Introduce the purpose of alerts in lecture only.

## Introducing OpenObserve

- **Week 1** — The instructor shows a vote change and its recorded event during the opening demonstration.
  Students do not need to set up the viewer.
- **Week 3** — Use `docker compose logs` for the application service during timeout recovery.
  Identify the process that wrote the message.
- **Week 4** — Students first use OpenObserve through the [staging SSH tunnel](networking.md#staging-access-paths).
  Use a prepared view to [compare VM and laptop requests](networking.md#worked-example) before and after the binding repair.
  Explain how the service’s messages reach the viewer.
  Time the tunnel and comparison within the 35-minute investigation and repeat the checks within the 30-minute repair period.
- **Week 5** — Copy a request ID from the browser response and insert it into a supplied search.
  Match the access failure to the corresponding backend event.
- **Weeks 6–8** — Compare a staging event with its logging statement and local debugger observations, trace the records behind a count and investigate a failed browser journey.
  Use the same revision and reproduce the action on staging before drawing conclusions from staging logs.
- **Week 9** — Compare attempts, evaluate dashboard counts and interpret a trace and a load report.

Staff should verify log ingestion on the staging VM before week 4 and provide response and log request IDs from week 5.
If a fresh event is missing, check the selected stream, time window and ingestion delay before concluding the request never arrived.

## Proposed lecture boundary

Use one slow results request to contrast three questions.
How often are results slow?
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

| Outcome                                                       | Bloom level | Practice                                                                                             | Individual check                                                                                           |
| ------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Interpret structured fields, severity and request identifiers | Understand  | Relate an event to the logging statement in the supplied backend.                                    | Identify what the event establishes and which fact is missing.                                             |
| Retrieve events for one request                               | Apply       | Trigger the symptom, find its ID and adapt a supplied OpenObserve query to isolate matching records. | Show the matching response and log record for a fresh request.                                             |
| Explain an observed failure using recorded evidence           | Analyze     | Compare a successful and failed attempt within the same interval.                                    | Given interleaved events, select the earliest supported discrepancy and a useful next check.               |
| Interpret a dashboard                                         | Analyze     | Compare the displayed failure count with underlying records for the same filters and period.         | Given two error records for one request, explain why counting error records may overstate failed requests. |

### Guidance in week 9

Use the [closed-poll workload and report](../plans/quality.md#worked-example) for the final 25 minutes.
Supply the dispatch log with the report.
Editing a setting alone cannot establish the load that ran.

In the first request comparison, guide students through selecting the staging stream, setting the time range and filtering by the successful request’s ID.
Include the query in the guide and show how to match the result to the response.

For the second request, give only the symptom and the question.
The results request times out.
Use a client that records a distinct ID before each attempt and a service that logs that same ID on receipt.
A timeout can leave the client without response headers.
A receipt event establishes arrival but leaves completion unresolved.
Which observation first distinguishes this attempt from the successful one, and what would you check next?

If the evidence suggests a stale deployment or stopped service, expect students to choose and perform the relevant Git or Docker checks using earlier practice.
Offer the following observations as optional hints in the task guide.

A missing record alone cannot establish that an operation never occurred.
Ask students to check the environment, filters, time range and whether the application emits the event.

## Proposal — Correlate a changed vote with a handler event

Retain for [request tracing](../competencies/cmp/trace-behavior.md) when overlapping requests have distinct IDs and independent commit evidence.

Proposed exercise.
Identify which of two events belongs to Ana’s change and show separately whether the change committed.

### Assume

Use a supplied read-only query in a separate session.

### Practise

Find the matching event and justify the match when timestamps coincide.

### Required capabilities

Send two requests to the same path within one second.
Match each distinct response ID to exactly one handler entry in the isolated stream.
Independently read the latest choice by poll and voter before and after the switch.
Distinguish absence from failed access.
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.
