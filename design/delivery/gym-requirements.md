# What SET needs from Debugging Gym

Use this brief in the product requirements discussion.
It records agreed course constraints and capabilities implied by the proposed labs.
The product session will settle the detailed workflows, interfaces and acceptance criteria.
Run the [live pilot](../topics/database.md#week-7-live-pilot-prerequisites) once the full application works.

## Three journeys to demonstrate

1. A teacher signs in, opens an exercise they own, follows its instructions and sees how many distinct students have submitted to it.
   A second teacher can exercise the documented access rules for a different owner.
2. A student signs in, opens the assigned exercise, submits an attempt, inspects its status and submits again.
   Both attempts remain identifiable.
   Another student can submit independently to the same or a different exercise.
3. A maintainer follows a browser request through the documented API, handler, service and repository to PostgreSQL.
   They can compare the response with stored rows, local debugger observations and staging events for that request.

## Capabilities implied by the lab plan

| Week | Working behavior to demonstrate | What course staff prepare separately |
| --- | --- | --- |
| [1](lab-lifecycle.md) | A fresh checkout starts with usable teacher and student accounts and a repeatable journey. | Pinned dependencies, setup checks and smoke test. |
| [2](collaboration.md) | Both exercise instruction links resolve to the expected content. Staff can identify the deployed revision. | Stale instructions, repair, PR and CI workflow and deployment checks. |
| [3](../topics/containers.md) | A saved attempt survives application restart and database container replacement with persistent storage. | Timeout, faulty mount configuration and a safe reset for disposable data. |
| [4](../topics/networking.md) | The browser reaches the API through Caddy. Staff can identify a successful request in the application log. | Loopback binding fault, SSH tunnel and prepared OpenObserve view. |
| [5](../topics/browser.md) | Browser and API agree on session identity and exercise access. Missing sessions and denied access can be distinguished using the API contract. | Disposable identities and tests for owners, other users and missing sessions. |
| [6](../topics/backend.md) | A valid submission follows a documented status rule. A developer can pause the relevant branch locally and compare its result with staging logs. | Local launch configuration, faulty branch, unit and regression tests. |
| [7](../topics/database.md) | Attempts retain submission, student and exercise IDs. A supplied join can retrieve names. The dashboard counts each student once per exercise. | Seed and reset scripts, independent filtering and counting faults, patches and [published cases](../assessment/assessment.md#week-7-counting-checks). |
| [8](../topics/testing.md) | A stable browser journey can run against a known revision and produce a reproducible result. | A workflow that omits the relevant test, its repair and example reports. |
| [9](../topics/observability.md) | Staff can follow a submission through Checking to a documented outcome and distinguish several events for one request from several requests. | A stuck submission, comparison attempt, dashboard, trace example and load report. |
| [10–11](../assessment/final.md#starting-repository) | A fresh checkout of the working release supports changes across a documented boundary and repeatable verification. | Publish a separate tested tag by week 6 with diagrams, seed data and passing tests. |

### Counting example for the working release

Seed X with attempts by A, A and B and Y with one by C.
The teacher sees two students for X and one for Y.
After A submits to X again, four attempts for X are stored and both displayed counts stay unchanged.
Resetting the example restores the original records.
The [optional history exercise](../curriculum/weeks.md#optional-history-join) does not establish a mandatory product feature.

## Agreed engineering constraints

- Use a FastAPI modular monolith, [cookie sessions](../../debugging-gym/docs/architecture/adr/ADR-006.md), PostgreSQL and Docker Compose.
  Keep the [request path](../topics/architecture.md) understandable in the code and diagrams.
  Document the API and expose the relevant request ID in responses and structured logs.
  Supply OpenObserve instrumentation and configuration.
- Support local work on Linux and macOS, with the course development shell and GitHub Actions for builds and tests.
  Verify staging on an individual NixOS VM with two CPUs and 4 GB RAM.
  Use HTTP through Caddy on the university network with disposable credentials.
  Keep pgAdmin and OpenObserve on VM loopback behind [SSH forwarding](../topics/networking.md#staging-access-paths).
- Verify a clean baseline before preparing [independent lab repositories](lab-lifecycle.md#repository-isolation).
  Keep deliberate defects, visible repairs, reset procedures and expected symptoms in the teaching materials.
  Keep the final project baseline free of deliberate faults.
- Distinguish the Gym’s exercise submissions from SET lab submissions.
  The [course assessment interface](../assessment/assessment.md#lab-submission-web-interface) owns official lab checking and quiz records.
  Moodle holds official grades and final submissions.
  Those workflows do not imply a gradebook inside the Gym.

## Questions for the product session

- What do teachers create or publish, what can each role see and how are exercises assigned?
- What constitutes an attempt, which statuses can it enter and what does the teacher’s count include when an attempt is pending or unsuccessful?
- What code, if any, must execute to evaluate an attempt?
  SET requires no execution of peer submissions.
  Settle isolation and resource limits before supporting untrusted execution.
- What peak traffic, data volume and response times should the [shared deployment](../topics/security.md#two-operating-scenarios) support for fewer than 300 students?
  Measure that workload separately from the individual VM pilot.
- How will staff identify a running build, restore a fixture without disturbing unrelated work and diagnose missing telemetry?
  Agree on the observable results before choosing commands or API paths.
