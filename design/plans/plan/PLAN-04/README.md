<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-04/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-04 · The service responds on the VM but the laptop cannot reach it

[Week 4](../../README.md) · [Edit plan](plan.ncl) · [Edit outcomes](outcomes.ncl)

## Overview

Prerequisites — [PLAN-02](../PLAN-02/README.md), [PLAN-03](../PLAN-03/README.md)

Quiz — QUIZ-04

Use the [Networking example](../../../plans/networking.md#worked-example) to separate the client location from the destination address.

See the [instructor guide](#instructor-guide), [operations and tools](#operations-and-tools), [competencies practised](#competencies-practised) and [assessment coverage](#assessment-coverage).

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-04//EX-01 · 1.
  Verify the running build](brief.md#exlab-04ex-01), [EX@LAB-04//EX-02 · 2.
  Trace the unreachable request](brief.md#exlab-04ex-02), [EX@LAB-04//EX-03 · 3.
  Retest the route](brief.md#exlab-04ex-03)
- [Topic notes](../../../plans/networking.md) · Release verification

## Lecture · 90 min

> **Problem.**
> A developer tests the staging API on the VM.
> A teammate tries it from a laptop on the lab network.
> The API answers on VM loopback.
> The laptop cannot connect at the assigned VM address and port.
> Both hosts should reach the API while the administrative viewer stays private.
> The team needs to let a customer try the release without exposing administrative data.

Building from source makes the checkout visible but takes time and can diverge from CI.
Compare pulling a pinned image.
Trace a laptop request through a published VM port to Caddy and the application.
Predict which destinations a loopback-only mapping accepts.
Introduce the exam format.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 35 min — 1.
  Verify the running build
- 35 min — 2.
  Trace the unreachable request
- 30 min — 3.
  Retest the route

## Check · Analyze

Identify the failed hop and show that the declared route and external HTTP response meet the requirement.
Report checkout and running build separately.
Leave identity unresolved if the build identifier is missing.

## Depth limit

Use the assigned IP and port.
Defer DNS administration, TLS provisioning and production operations.

## Curriculum inventory

Students have applied a patch and used staging in the persistence investigation.
Assigned staging VM and laptop.
Host, requested commit, SSH, build and identity commands.
Host-labelled curl commands, known poll ID, diagram and filtered viewer.
Binding patch, deployment and identity probes.
Run the identity probe on the VM so it works before the repair.
Missing build metadata blocks verification.
A checkout alone cannot identify the running build.
Serve a known poll ID on one read-only path through Caddy.
A fixed body suffices.
Exclude writes, database access and login.
A default proxy page must fail the check.

| Outcome                | Bloom level | Requires | Student action                                                         | Success criterion                                                                                     | Depth limit                                                                         |
| ---------------------- | ----------- | -------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| OUT:verify-build       | Apply       | —        | Deploy the requested revision over SSH and identify the running build. | Match the requested revision to the checkout and running build, reporting each identifier separately. | Use the supplied build and identity checks.                                         |
| OUT:locate-failed-hop  | Analyze     | —        | Locate the failed hop using three direct requests.                     | Explain the three initial results using the running binding.                                          | Use the supplied route and probes. A missing event alone cannot locate the failure. |
| OUT:verify-publication | Analyze     | —        | Verify the corrected publication and viewer isolation.                 | Match all three responses to events and verify the private viewer.                                    | Use the supplied route and patch. A missing event alone cannot locate the failure.  |

## Instructor guide

Both hosts should reach the API while the administrative viewer stays private.
Inspect the running loopback-only publication on VM port 8080.
Compare it with the Caddy upstream route.
Keep the [viewer tunnel](../../../plans/networking.md#staging-access-paths) separate from direct application requests.
The 180-minute lab includes 100 minutes for the 3 exercises and 80 minutes for the shared routine.
Send one direct HTTP request at a time.
Bypass proxies and forwarding.
Keep method, path and port fixed.
VM loopback succeeds.
VM and laptop requests to the assigned IP fail to connect before repair.
Separate connection failure from HTTP status.
Isolate the student’s application and path in OpenObserve.
Match successive successful requests to distinct events by time, path and status.
Allow for ingestion delay and repeat a successful control before interpreting silence.

### 1. Verify the running build · 35 minutes

|                                                                                                                                                                                                                                                                  Minutes | Action and expected observation                                                                                                                                          | Support and pilot notes | Outcomes |
| -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------- | -------- |
|                                                                                                                                                                                                                                                                       35 | **Student practice** · [EX@LAB-04//EX-01 · 1. Verify the running build](brief.md#exlab-04ex-01) · ACT@LAB-04//EX-01//verify-build — Connect to the assigned VM over SSH. |
| Check the host and checkout, build and deploy, then compare the running revision with the requested one.<br>**Student decisions** · Which observation identifies the serving build?<br>**Expected results** · Compare requested, checked-out and running IDs separately. |
|                                                                                                                                                                                                                        Missing runtime metadata leaves identity unknown. | Run the identity probe on the VM so it works before the repair.                                                                                                          |
|                                                                                                                                                                                                                              Missing build metadata blocks verification. |
|                                                                                                                                   A checkout alone cannot identify the running build.<br>**Supplied choices** · Host, requested commit, SSH, build and identity commands | OUT:verify-build                                                                                                                                                         |

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Which revision is serving requests on the VM, and what evidence distinguishes it from the checkout?

**Question 1 · Expected evidence** · Show the VM identity, checkout and running revision.
Explain which observation establishes what is serving requests.

**Suggested hint** · Which observation came from the running service itself?

### 2. Trace the unreachable request · 35 minutes

|                                                                                                                                                                                                                                                                                                            Minutes | Action and expected observation                                                                                                                                            | Support and pilot notes | Outcomes |
| -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- | -------- |
|                                                                                                                                                                                                                                                                                                                 35 | **Student practice** · [EX@LAB-04//EX-02 · 2. Trace the unreachable request](brief.md#exlab-04ex-02) · ACT@LAB-04//EX-02//probe — Open OpenObserve through the SSH tunnel. |
|                                                                                                                                                                                                                                                                            From the VM, use curl against loopback. |
|                                                                                                                                                                                                                                 Verify the poll ID and match the response to a new event by time, path and status. |
|                                                                                                                                                                                                                                                   Predict and try the assigned VM IP from the VM, then the laptop. |
|                                                                                                                                                                                                                                                                                        Refresh after each attempt. |
| Identify the running container and inspect the published address and Caddy route to explain the two failures.<br>**Student decisions** · Which destination should fail from each host? · Can a missing event locate the failed hop?<br>**Expected results** · Only VM loopback returns the poll and a fresh event. |
|                                                                                                                                                                                                                                                                    Both assigned-address attempts fail to connect. |
|                                                                                                                                                                                                                                                                             The publication excludes that address. | If several events match, pause other traffic and repeat the request in a fresh time window.                                                                                |
|                                                                                                                                                                                                                       If the control event is missing, check the stream, filters, time window and ingestion delay. |
|                                                                                                                                                       Repeat the successful control before interpreting silence.<br>**Supplied choices** · Host-labelled curl commands, known poll ID, diagram and filtered viewer | OUT:locate-failed-hop                                                                                                                                                      |

**Exercise checkpoint**

Incomplete checkpoint.
This draft has no questions yet.

### 3. Retest the route · 30 minutes

|                                                                                                                                                                                                                                                      Minutes | Action and expected observation                                                                                                                                                                               | Support and pilot notes | Outcomes |
| -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- | -------- |
|                                                                                                                                                                                                                                                           30 | **Student practice** · [EX@LAB-04//EX-03 · 3. Retest the route](brief.md#exlab-04ex-03) · ACT@LAB-04//EX-03//retest — Advance the checkout to the patch and verify that loopback still reports the old build. |
|                                                                                                                                                                                                                                                    Redeploy. |
|                                                                                                                                                                                                Compare the running revision with the intended release again. |
|                                                                                                                                                                                                         Verify both publications and the unchanged upstream. |
|                                                                                                                                                                                                                     Repeat all three requests one at a time. |
|                                                                                                                                                                    Verify the poll ID each time and match each response to a distinct new application event. |
| Check the viewer still binds only to loopback.<br>**Student decisions** · Which observations verify the route and private viewer? · What would a laptop-only failure leave unresolved?<br>**Expected results** · Both bindings reach the unchanged upstream. |
|                                                                                                                                                                                                          Three direct responses match three distinct events. |
|                                                                                                                                                                                                                                The viewer stays on loopback. | If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.                                                                                           |
|                                                                                                                The results alone cannot identify a particular firewall or VPN fault.<br>**Supplied choices** · Binding patch, deployment and identity probes | OUT:verify-publication                                                                                                                                                                                        |

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. How do the bindings explain your connection results, and what would you check if only the laptop request failed?

**Question 1 · Expected evidence** · Identify whose loopback the SSH shell uses and explain all three initial results from the original binding.
Show both bindings after repair, the poll ID from the direct laptop request and its matching event.
If only the laptop failed while the VM still reached its assigned IP, explain why loopback alone would no longer fit and choose the next check.

**Suggested hint** · Mark the machine that originates each request on the host diagram.

## Teaching links

Demonstrations show what a prompt asks for.
Actual performance and help received can vary.
Unlisted items have unknown coverage.

| Source                          | Role                    | Item                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------------- | ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lecture                         | Exposure                | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)<br>[CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)<br>[PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication) |
| ACT@LAB-04//EX-01//verify-build | 2. Guided practice      | [CMP:verify-deployment · Verify a deployed revision](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                 |
| ACT@LAB-04//EX-02//probe        | 2. Guided practice      | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-04//EX-02//probe        | 4. Guided practice      | [CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                            |
| ACT@LAB-04//EX-02//probe        | 6. Assumed prerequisite | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-04//EX-02//probe        | 6. Guided practice      | [CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-04//EX-02//probe        | 6. Guided practice      | [PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication)                                                                                                                                                                                                                                   |
| ACT@LAB-04//EX-02//probe        | 6. Guided practice      | [CMP:localize-reachability-failure · Localize a service reachability failure](../../../competencies/cmp/localize-reachability-failure.md)                                                                                                                                                                                                                                                                            |
| ACT@LAB-04//EX-03//retest       | 2. Guided practice      | [CMP:verify-deployment · Verify a deployed revision](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                 |
| ACT@LAB-04//EX-03//retest       | 3. Assumed prerequisite | [CMP:verify-deployment · Verify a deployed revision](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                 |
| ACT@LAB-04//EX-03//retest       | 4. Assumed prerequisite | [CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-04//EX-03//retest       | 4. Guided practice      | [PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication)                                                                                                                                                                                                                                   |
| ACT@LAB-04//EX-03//retest       | 5. Guided practice      | [CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                            |
| OUT:verify-build                | Required for outcome    | [CMP:verify-deployment · Verify a deployed revision](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                 |
| OUT:locate-failed-hop           | Required for outcome    | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)<br>[CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)<br>[PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication) |
| OUT:verify-publication          | Required for outcome    | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)<br>[CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)<br>[PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication) |
| CHECK@LAB-04//EX-01//build-demo | Demonstration (guided)  | [CMP:verify-deployment · Verify a deployed revision](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                 |
| CHECK@LAB-04//EX-03//route-demo | Demonstration (guided)  | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)<br>[CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)<br>[PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication) |

## Operations and tools

Each row shows one expected path.
Students may take another path.
Results describe what to look for.
Only tools identified in the pilot or its linked instructions are named.

| Activity                        | Operations and tools                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| ACT@LAB-04//EX-01//verify-build | OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · Connect to the assigned VM and compare the checkout with the requested commit. The assigned host, requested commit and checkout ID are recorded separately. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git))<br>OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · Build and deploy the checkout. Probe the embedded revision over VM loopback. The reported build matches the requested revision or remains unverified. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-04//EX-02//probe        | OP@LAB-04//EX-02//ACT:probe//check-viewer-binding · Check the viewer binding on the VM and open the filtered OpenObserve view through SSH. The viewer listens only on VM loopback and is reachable through the tunnel. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve))<br>OP@LAB-04//EX-02//ACT:probe//request-loopback · Request the poll directly over VM loopback and verify its ID. The response contains the assigned poll ID. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))<br>OP@LAB-04//EX-02//ACT:probe//match-control-event · Match the control to a fresh event by time, path and status. The loopback control has a matching event. (Guided practice · [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve))<br>OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · Predict and try the same direct request to the assigned IP from the VM and then the laptop. Refresh the stream after each attempt. Both connections fail before HTTP. Neither produces a matching event. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve))<br>OP@LAB-04//EX-02//ACT:probe//inspect-publication-route · Inspect the running container’s publication and the Caddy route. Caddy publishes port 8080 only on VM loopback and routes the poll path to the application. (Assumed prerequisite · [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-04//EX-02//ACT:probe//explain-destinations · Explain which destinations the publication accepts. The binding explains both failures. (Guided practice · No tools)                                                                                                            |
| ACT@LAB-04//EX-03//retest       | OP@LAB-04//EX-03//ACT:retest//advance-checkout · Advance the VM checkout to the supplied binding patch and inspect the diff. The checkout adds the assigned IP and retains loopback. The viewer configuration is unchanged. (Assumed prerequisite · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git))<br>OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · Probe the running revision over VM loopback before redeploying. The old build still serves requests. A missing ID leaves the build unverified. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))<br>OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · Redeploy and compare the serving revision and routes. The VM serves the patched commit on both addresses with the original upstream. (Assumed prerequisite · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-04//EX-03//ACT:retest//repeat-requests · Repeat all three requests one at a time. Each response identifies the assigned poll. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))<br>OP@LAB-04//EX-03//ACT:retest//match-events · Match the responses to fresh application events. Three distinct events confirm the route. (Guided practice · [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve))<br>OP@LAB-04//EX-03//ACT:retest//recheck-publication · Recheck the viewer publication and refresh it through SSH. The viewer remains bound only to VM loopback. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve)) |

## Competencies practised

These proposed links describe guided practice.
They add no individual passing requirements.

| Outcome                | Targets                                                                                                                                                                                                                                                                                                  | What the evidence can establish                                                                                                                                          |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| OUT:verify-build       | [CMP:verify-deployment · Verify a deployed revision](../../../competencies/cmp/verify-deployment.md) · match-build/basic                                                                                                                                                                                 | Students compare the supplied revision with checkout and running identifiers using a prepared lookup. Selecting a CI artifact remains untested.                          |
| OUT:locate-failed-hop  | [CMP:localize-reachability-failure · Localize a service reachability failure](../../../competencies/cmp/localize-reachability-failure.md) · compare-probes/basic, bound-failure/basic<br>[CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md) · compare-trace/basic | The supplied probes let students compare expected and observed responses. Changing only the destination on the VM narrows the failure without requiring probe selection. |
| OUT:verify-publication | [CMP:localize-reachability-failure · Localize a service reachability failure](../../../competencies/cmp/localize-reachability-failure.md) · compare-probes/basic<br>[CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md) · match-events/basic                       | Students repeat the prepared probes after the supplied patch and match each response to its event. They do not design a new route.                                       |

## Assessment coverage

Use these as [sampled practical checks](../../../assessment/assessment.md#frequency).
Record hints given.
Neither adds points or a passing requirement.

Levels describe what the prompt can reveal.
Individual attainment depends on the response and help received.

| Check                                                    | Related outcomes                              | What to check                                                                                                                                                                                                                                                                                                                                                   | Guidance and limits                                                                                   | Indicator levels            |
| -------------------------------------------------------- | --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | --------------------------- |
| Proposed demonstration · CHECK@LAB-04//EX-01//build-demo | OUT:verify-build                              | Show the VM identity, checkout and running revision. Explain which observation establishes what is serving requests.                                                                                                                                                                                                                                            | guided · Supply the commands. A matching checkout alone is insufficient.                              | Indicator levels unresolved |
| Proposed demonstration · CHECK@LAB-04//EX-03//route-demo | OUT:locate-failed-hop, OUT:verify-publication | Identify whose loopback the SSH shell uses and explain all three initial results from the original binding. Show both bindings after repair, the poll ID from the direct laptop request and its matching event. If only the laptop failed while the VM still reached its assigned IP, explain why loopback alone would no longer fit and choose the next check. | guided · Provide the host diagram and prepared view. A working tunnel cannot establish direct access. | Indicator levels unresolved |
