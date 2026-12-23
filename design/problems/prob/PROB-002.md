# PROB-002 · A staging service responds only on the VM

A developer gets the expected API response on the staging VM using its loopback address.
A teammate on a laptop cannot connect to the same service at the VM’s assigned address.

The teammate should be able to reach the API from the lab network while the administrative viewer stays private.
A Software Project team needs that distinction when giving a customer access to a trial deployment.

## Exercises

- [Trace the unreachable request](../../plans/plan/PLAN-004/brief.md#lab-04ex-02) — Which addresses accept requests, and which service answers them?
- [Retest the route](../../plans/plan/PLAN-004/brief.md#lab-04ex-03) — Can both hosts reach the poll while the viewer stays private?
