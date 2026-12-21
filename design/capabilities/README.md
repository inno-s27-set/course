# Capabilities

A capability describes a behavior, control or observation that an [exercise](../exercises/README.md) requires.
Give it a separate record if it can be checked independently or supplied by another provider.

- [CAP-001 · Save and retrieve an identifiable record](cap/CAP-001.md)
- [CAP-002 · Restart one service](cap/CAP-002.md)
- [CAP-003 · Replace one service container](cap/CAP-003.md)
- [CAP-004 · Trace a write to storage](cap/CAP-004.md)
- [CAP-005 · Reattach persistent storage](cap/CAP-005.md)
- [CAP-006 · Serve a recognizable application response](cap/CAP-006.md)
- [CAP-007 · Change and inspect a published endpoint](cap/CAP-007.md)
- [CAP-008 · Compare direct requests from two hosts](cap/CAP-008.md)
- [CAP-009 · Match a request to an application event](cap/CAP-009.md)
- [CAP-010 · View private logs through a tunnel](cap/CAP-010.md)
- [CAP-011 · Distinguish concurrent requests by identifier](cap/CAP-011.md)
- [CAP-012 · Identify the running build independently of the checkout](cap/CAP-012.md)
- [CAP-013 · Inspect revision-specific check results](cap/CAP-013.md)
- [CAP-014 · Inspect a decision across a call boundary](cap/CAP-014.md)
- [CAP-015 · Read current choices for one poll](cap/CAP-015.md)
- [CAP-016 · Inspect a vote acknowledgement and a results response](cap/CAP-016.md)
- [CAP-017 · Compare owner and non-owner actions on an open resource](cap/CAP-017.md)
- [CAP-018 · Replay the same actions with different assertions](cap/CAP-018.md)
- [CAP-019 · Trace one result across component boundaries](cap/CAP-019.md)
- [CAP-020 · Account for every scheduled request in a timed run](cap/CAP-020.md)

## Adding a capability

Create `cap/CAP-NNN.md` with the next unused number and link it here.
Keep the ID through renames and never reuse retired numbers.
Describe a test that would establish support. Keep product names and evidence in the [software variants](../software-variants/README.md).
