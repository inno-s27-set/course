<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-04/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-04 · Week 4 · Activities

[Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Activity schedule

### Lecture activities · 90 minutes

Building from source makes the checkout visible but takes time and can diverge from CI.
Compare pulling a pinned image.
Trace a laptop request through a published VM port to Caddy and the application.
Predict which destinations a loopback-only mapping accepts.
Introduce the exam format.

### Lab activities · 180 minutes

The 180-minute lab includes 100 minutes for the 3 exercises and 80 minutes for the shared routine.

### 1. Verify the running build · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Support and pilot notes |
| ------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|      35 | **Student practice** · [EX@LAB-04//EX-01 · 1. Verify the running build](brief.md#exlab-04ex-01) · ACT@LAB-04//EX-01//verify-build — Connect to the assigned VM over SSH. Check the host and checkout, build and deploy, then compare the running revision with the requested one. <a id="step-actlab-04ex-01verify-build"></a>[Operations](evidence.md#op-actlab-04ex-01verify-build)<br>**Expected observation** · The reported build matches the requested revision or remains unverified. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-04//EX-01//build-demo

Which revision is serving requests on the VM, and what evidence distinguishes it from the checkout?

[Assessment evidence](evidence.md#checklab-04ex-01build-demo)

### 2. Trace the unreachable request · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Support and pilot notes |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------- |
|      35 | **Student practice** · [EX@LAB-04//EX-02 · 2. Trace the unreachable request](brief.md#exlab-04ex-02) · ACT@LAB-04//EX-02//probe — Open OpenObserve through the SSH tunnel. From the VM, use curl against loopback. Verify the poll ID and match the response to a new event by time, path and status. Predict and try the assigned VM IP from the VM, then the laptop. Refresh after each attempt. Identify the running container and inspect the published address and Caddy route to explain the two failures. <a id="step-actlab-04ex-02probe"></a>[Operations](evidence.md#op-actlab-04ex-02probe)<br>**Expected observation** · The binding explains both failures. | Guided practice         |

**Exercise checkpoint**

Incomplete checkpoint.
This draft has no questions yet.

### 3. Retest the route · 30 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Support and pilot notes |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------- |
|      30 | **Student practice** · [EX@LAB-04//EX-03 · 3. Retest the route](brief.md#exlab-04ex-03) · ACT@LAB-04//EX-03//retest — Advance the checkout to the patch and verify that loopback still reports the old build. Redeploy. Compare the running revision with the intended release again. Verify both publications and the unchanged upstream. Repeat all three requests one at a time. Verify the poll ID each time and match each response to a distinct new application event. Check the viewer still binds only to loopback. <a id="step-actlab-04ex-03retest"></a>[Operations](evidence.md#op-actlab-04ex-03retest)<br>**Expected observation** · The viewer remains bound only to VM loopback. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-04//EX-03//route-demo

How does the original binding explain all three connection results?
Show both repaired bindings, the poll ID returned directly to the laptop and the matching application event.
If only the laptop failed while the VM could still reach its assigned IP, what would you check next and why?

[Assessment evidence](evidence.md#checklab-04ex-03route-demo)
