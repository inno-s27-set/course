---
id: doc-16
title: >-
  Lecture Polls lab progression from local execution to cross-boundary
  observability
created_date: '2026-12-27T21:31:33Z'
updated_date: '2026-12-27T21:37:17Z'
labels:
  - curriculum
  - labs
---
## From a local vote to an independent investigation

Follow one Lecture Polls action throughout the course. Ana votes A, switches to B, and expects only B to count. Each lab starts from its own reproducible snapshot. Students carry knowledge forward even when they missed a lab. The table describes what students take responsibility for. A supplied snapshot may already run services that students will study later.

| Lab | System and incident | What students establish |
| --- | --- | --- |
| 1 | Run the Python tally in a fresh checkout and pinned shell. | Use output, errors and exit status to distinguish a startup failure from a wrong tally. |
| 2 | A merged fix appears absent on staging. | Compare Git, CI logs and the serving revision to identify which code ran. |
| 3 | Replace a container and recover a vote. | Relate the image, container logs, mount and named volume to the data that survives replacement. Keep any supplied Compose dependencies opaque. |
| 4 | The VM responds but the laptop cannot reach it. | Compare probes from both machines with port publication and access logs. Explain what an absent event can establish. |
| 5 | A teacher cannot close their poll. | Match the browser request and response to a server event by request ID. Compare owner and non-owner outcomes without exposing credentials. |
| 6 | A valid switch returns the wrong status. | Follow the handler in a debugger and add or adjust a structured event that distinguishes two branches. Find it in centralized logs. |
| 7 | The total is right but the choice is wrong. | Follow the backend connection to PostgreSQL through Compose service discovery. Compare the stored row, aggregation and response for the same poll. Inspect query timing. |
| 8 | CI passes despite a wrong result. | Run the full stack, verify its revision and exercise a per-choice regression check. Read a counter, gauge and latency histogram. Change one metric and check its behavior against known traffic. |
| 9 | Clients time out while a dashboard looks healthy. | Follow a trace across services, inspect parent and child spans, and add or adjust one span. Correlate it with logs and compare aggregate metrics with all dispatched requests. |
| 10 | Investigate a supplied fault independently. | Select evidence across boundaries, rule out a plausible competing cause, compare repairs and verify the preferred one under a changed condition. Use familiar tools throughout. |

## What instructors supply

Provide a resettable working baseline and a supplied change wherever the exercise investigates a regression. For repair comparisons, make both candidates available from the outset and apply each to the same faulty state. Supply inputs, expected behavior and a way to verify the running revision. A setup exercise can end with a successful reproduction. See doc-4 for assessment with visible patches and doc-5 for ownership.

Fade the procedure. In Labs 1–2 give commands and expected observations. In 3–4 give a comparison procedure and ask for an interpretation. In 5–6 give competing explanations and let students choose evidence. In 7–8 give acceptance criteria and ask for a discriminating experiment. In 9 ask guiding questions while students choose queries, filters and experiments. In 10 supply the incident, materials and assessment criteria and leave the investigation sequence to the student.

## What the system must make observable

By Lab 8, provide a Compose stack with Caddy serving the frontend and proxying FastAPI, PostgreSQL on persistent storage, and centralized telemetry. Supply the collection infrastructure. The proposed route is OpenTelemetry Collector to OpenObserve. Verify signal support and resource cost on the teaching VM before settling the configuration. Allow the existing log path during migration and prevent duplicate ingestion.

Use metrics to establish frequency and latency over a defined window, traces to locate time across instrumented boundaries, and structured logs to explain decisions. Propagate trace context across a real service boundary and expose a lookup from a browser-visible request ID to the trace. Label database client spans accurately. They show caller-observed time. Check persisted state separately. Keep request IDs out of metric labels and credentials out of telemetry.

## Worked comparison for Lab 9

A supplied change makes the results endpoint repeat database queries. One candidate extends a timeout. Another removes redundant queries. Supply a closed poll and a repeatable client that records dispatch, completion and timeout. Ask which requests enter the dashboard denominator, where time goes for a slow request, and which observation could disprove the proposed cause.

Compare baseline, fault and both candidates with the same input. Count timeouts even when a request has no completion event. Match a slow trace to its logs and compare query counts. Repeat under a different workload. Check response correctness as well as latency. Treat this as an example to rehearse, not a measured result.

## Readiness for Lab 10

Practise all three signals by the end of Lab 9. In the supervised investigation, reward evidence that distinguishes explanations. A student can justify why a signal is uninformative. Require matched observations across a boundary, a prediction that separates candidates and a check under a changed input. A patch description alone earns no diagnostic credit. Rehearse within the existing session budgets, including reset and submission, and reduce scope if new operations crowd out investigation.

## Implementation tasks

- TASK-117 · Run the Lab 1 Python tally and diagnose startup failures
- TASK-118 · Trace the Lab 2 merge through CI to the serving revision
- TASK-259 · Explain Lab 3 vote persistence across container replacement
- TASK-119 · Locate the Lab 4 reachability failure from laptop and VM
- TASK-120 · Correlate Lab 5 browser requests with authorization events
- TASK-121 · Connect Lab 6 debugger decisions to structured logs
- TASK-260 · Trace the Lab 7 vote through Compose and PostgreSQL
- TASK-262 · Verify Lab 8 regressions and interpret service metrics
- TASK-263 · Investigate Lab 9 timeouts with logs, metrics and traces
- TASK-264 · Diagnose a Lab 10 fault across boundaries and defend a repair

TASK-261 supplies the shared Compose and telemetry infrastructure for Labs 8–10. TASK-116 and TASK-95 rehearse Labs 7 and 10 respectively. TASK-126 reviews the program through the Week 11 defense. See doc-3 for the weekly planning procedure.
