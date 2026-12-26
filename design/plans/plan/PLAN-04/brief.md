<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-04/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 4 · The service responds on the VM but the laptop cannot reach it

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-04//EX-01

1. Verify the running build · 35 min

Draft exercise.
No implementation available.

- ACT@LAB-04//EX-01//verify-build · 35 min — Connect to the assigned VM over SSH.
  Check the host and checkout, build and deploy, then compare the running revision with the requested one.

**Required capabilities**

- CAP@LAB-04//EX-01//baseline — Use SSH to inspect the assigned VM, requested commit and checkout.
  Build and deploy there.
  Probe the embedded running revision over VM loopback before any binding repair.

### EX@LAB-04//EX-02

2. Trace the unreachable request · 35 min

Draft exercise.
No implementation available.

**Goal**

Locate the failed hop using three direct requests.
Explain the three initial results using the running binding.

**Assume**

Students can inspect the running container, apply a supplied patch and deploy the chosen revision.

**Practise**

Identify whose [loopback](../../../../wiki/networking.md#loopback-address) each client uses.
Read the [published port](../../../../wiki/networking.md#published-port) and [predict which requests can use it](../../../../wiki/networking.md#loopback-only-publication).
Send each request and match successful requests to events.

**Constraints**

Use the assigned VM from [inside the university network](../../../constraints/con/deployment-access.md).
Supply host-labelled commands and a prepared log view to fit the [exercise budget](../../../constraints/con/investigation-time.md).

- ACT@LAB-04//EX-02//probe · 35 min — Open OpenObserve through the SSH tunnel.
  From the VM, use curl against loopback.
  Verify the poll ID and match the response to a new event by time, path and status.
  Predict and try the assigned VM IP from the VM, then the laptop.
  Refresh after each attempt.
  Identify the running container and inspect the published address and Caddy route to explain the two failures.

**Required capabilities**

- CAP@LAB-04//EX-02//binding — Inspect the running loopback-only publication on VM port 8080.
  Compare it with the Caddy upstream route.
- CAP@LAB-04//EX-02//events — Isolate the student’s application and path in OpenObserve.
  Match successive successful requests to distinct events by time, path and status.
  Allow for ingestion delay and repeat a successful control before interpreting silence.
- CAP@LAB-04//EX-02//requests — Bypass proxies and forwarding.
  Keep method, path and port fixed.
  VM loopback succeeds.
  VM and laptop requests to the assigned IP fail to connect before repair.
  Separate connection failure from HTTP status.
- CAP@LAB-04//EX-02//response — Serve a known poll ID on one read-only path through Caddy.
  A fixed body suffices.
  Exclude writes, database access and login.
  A default proxy page must fail the check.
- CAP@LAB-04//EX-02//viewer — Refresh the viewer through SSH while probing the application directly.
  Verify the viewer binds only to VM loopback.

### EX@LAB-04//EX-03

3. Retest the route · 30 min

Draft exercise.
No implementation available.

**Goal**

Verify the corrected publication and viewer isolation.
Match all three responses to events and verify the private viewer.

**Assume**

Students can inspect the running container, apply a supplied patch and deploy the chosen revision.

**Practise**

Identify whose [loopback](../../../../wiki/networking.md#loopback-address) each client uses.
Read the [published port](../../../../wiki/networking.md#published-port) and [predict which requests can use it](../../../../wiki/networking.md#loopback-only-publication).
Send each request and match successful requests to events.

**Constraints**

Use the assigned VM from [inside the university network](../../../constraints/con/deployment-access.md).
Supply host-labelled commands and a prepared log view to fit the [exercise budget](../../../constraints/con/investigation-time.md).

- ACT@LAB-04//EX-03//retest · 30 min — Advance the checkout to the patch and verify that loopback still reports the old build.
  Redeploy.
  Compare the running revision with the intended release again.
  Verify both publications and the unchanged upstream.
  Repeat all three requests one at a time.
  Verify the poll ID each time and match each response to a distinct new application event.
  Check the viewer still binds only to loopback.

**Required capabilities**

- CAP@LAB-04//EX-03//binding — Inspect the running loopback-only publication on VM port 8080.
  Add the assigned IP and redeploy, preserving loopback, upstream route, application code and poll data.
- CAP@LAB-04//EX-03//events — Isolate the student’s application and path in OpenObserve.
  Match successive successful requests to distinct events by time, path and status.
  Allow for ingestion delay and repeat a successful control before interpreting silence.
- CAP@LAB-04//EX-03//requests — Bypass proxies and forwarding.
  Keep method, path and port fixed.
  VM loopback succeeds.
  VM and laptop requests to the assigned IP fail to connect before repair.
  All three return the poll after repair.
  Separate connection failure from HTTP status.
- CAP@LAB-04//EX-03//response — Serve a known poll ID on one read-only path through Caddy.
  A fixed body suffices.
  Exclude writes, database access and login.
  A default proxy page must fail the check.
- CAP@LAB-04//EX-03//revision — Advance only the checkout to the binding patch.
  The loopback probe must still identify the old build until redeployment, then the patched commit.
  A missing embedded ID leaves identity unresolved.
- CAP@LAB-04//EX-03//viewer — Refresh the viewer through SSH while probing the application directly.
  Verify the viewer binds only to VM loopback before and after redeployment.

## Other requirements

- Restore the original release and loopback-only publication with the same poll before each comparison.
  Save evidence and student edits first.
- The pilot lacks a running API, application events and embedded build ID.
  Rehearse the stale build, bindings, direct requests and tunnel with a student account and laptop on the university network.
  VM smoke checks leave these controls unverified.
- Check · CHECK@LAB-04//EX-01//build-demo — Use SSH to inspect the assigned VM, requested commit and checkout.
  Build and deploy there.
  Probe the embedded running revision over VM loopback before any binding repair.
  Include a missing-ID control.
- Check · CHECK@LAB-04//EX-03//route-demo — Inspect the running loopback-only publication on VM port 8080.
  Add the assigned IP and redeploy, preserving loopback, upstream route, application code and poll data.
  Bypass proxies and forwarding.
  Keep method, path and port fixed.
  VM loopback succeeds.
  VM and laptop requests to the assigned IP fail to connect before repair.
  All three return the poll after repair.
  Separate connection failure from HTTP status.
  Match the fresh laptop response to its application event.

## Gaps and verification

- Specify the lecture activities and their software needs.
- EX@LAB-04//EX-01 lacks a lab implementation.
- EX@LAB-04//EX-02 lacks a lab implementation.
- EX@LAB-04//EX-03 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
