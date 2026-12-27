<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-01/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-01 · A teammate cannot start the application

[Week 1](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — none

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-01//EX-01 · 1.
  Check your development environment](brief.md#exlab-01ex-01), [EX@LAB-01//EX-02 · 2.
  Run the vote counter](brief.md#exlab-01ex-02), [EX@LAB-01//EX-03 · 3.
  Review a patch and repeat the check](brief.md#exlab-01ex-03)
- [Instructor notes](../../../delivery/lab-lifecycle.md)
- Software Project — Runnable foundation

## Lecture · 90 min

> **Problem.**
> A teammate clones Lecture Polls and tries to run the vote counter for one voter who switches from A to B.
> The counter is not available in a new terminal, or a host Python with different packages runs instead.
> The same pinned tools run the counter and predict that only the latest choice counts.
> Every later week builds on this checkout.
> An unreproducible start makes later faults impossible to compare.

Start the running poll-17 example in its smallest form: Ana votes A, then switches to B, and a Python dictionary keyed by voter predicts her latest choice.
Predict the latest choice for each voter in a Python dictionary.
A Nix shell pins project tools but requires activation in each new terminal.
Compare what a host installation makes available.
Finish by running a known revision from a fresh checkout and recording any step done only on a partner machine.

## Lab · 180 min

- 110 min — 1.
  Check your development environment
- 25 min — 2.
  Run the vote counter
- 45 min — 3.
  Review a patch and repeat the check

**Target Bloom level** · Apply

## Depth limit

Use the platform guide.
Defer Nix authoring and independent Git recovery.

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · Prior C and Java programming experience — Running Java programs is expected background.
  No Python fluency or measured setup proficiency follows. ([design/curriculum/overview.md#L179-L185](../../../../design/curriculum/overview.md#L179-L185)).
  Earlier weeks — None mapped

### Expected and scheduled outcomes

Use the platform guide to run the local smoke check from a fresh terminal.
Undecided — knowledge.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `LVL@CMP:run-known-revision//start-and-check/basic` · No mapped introduction or practice or check
- **[Expected](plan.ncl)** · `TOOL@TOPIC:shell//terminal-and-shell` · No mapped introduction or practice or check
  - Incidental use · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **[Expected](plan.ncl)** · `TOOL@TOPIC:devshell//nix` · No mapped practice or check
  - Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Unknown mapping** · `CMP:run-known-revision` · level unknown
  - Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Unknown mapping** · `CMP:explain-transformation` · level unknown
  - Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:devshell//direnv`
  - Incidental use · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Additional** · `TOOL@TOPIC:python//python-interpreter`
  - Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Actual coverage remains unknown outside the [review limits](../../../coverage.md#plan-01).

No requirements mapped.

## Exercise checkpoints

### 1. Check your development environment

Incomplete checkpoint.
This draft has no questions yet.

### 2. Run the vote counter

Incomplete checkpoint.
This draft has no questions yet.

### 3. Review a patch and repeat the check

Incomplete checkpoint.
This draft has no questions yet.
