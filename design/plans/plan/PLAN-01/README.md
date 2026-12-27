<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-01/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-01 · A teammate cannot start the application

[Week 1](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — none

See the [instructor guide](#instructor-guide), [operations and tools](#operations-and-tools), [weekly learning outcomes](#weekly-learning-outcomes) and [assessment coverage](#assessment-coverage).

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-01//EX-01 · 1.
  Check your development environment](brief.md#exlab-01ex-01), [EX@LAB-01//EX-02 · 2.
  Run the vote counter](brief.md#exlab-01ex-02), [EX@LAB-01//EX-03 · 3.
  Diagnose a failed run](brief.md#exlab-01ex-03)
- [Instructor notes](../../../delivery/lab-lifecycle.md)
- Software Project — Runnable foundation

Did the tally start, and did it count the latest vote?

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
  Diagnose a failed run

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

Use the supplied commands locally, predict both counts and distinguish a missing script from a completed run with stale A by citing both streams and status.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:shell//shell-session` · apply
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:shell//path` · apply
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:devshell//devshell` · apply
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:python//dictionary` · apply
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
  - Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
  - Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `PRIN@TOPIC:database//latest-accepted-update` · apply
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
  - Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
  - Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:shell//standard-streams` · apply
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
  - Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-03//CHECK:classify//show](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:shell//exit-status` · apply
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
  - Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-03//CHECK:classify//show](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:run-known-revision//start-and-check/basic`
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
- **[Expected](plan.ncl)** · `LVL@CMP:explain-transformation//predict-values/basic`
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
  - Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
  - Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:run-known-revision//interpret-run/basic`
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Check · [W1 lab checkpoint · OP@LAB-01//EX-03//CHECK:classify//show](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `TOOL@TOPIC:shell//terminal-and-shell` · No mapped check
  - Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Use the platform guide and TA installation help.
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Refer unresolved installs to staff and let students trace on paper.
  - Incidental use · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · Collect the trace before revealing the worked output.
  - Incidental use · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Incidental use · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · Model immediate status capture.
  - Incidental use · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the patch, review checklist and reversal commands.
  - Incidental use · [W1 lab checkpoint · OP@LAB-01//EX-03//CHECK:classify//show](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Practice · [W1 lab · labs/lab-01/lab/exercises/exercise-03/README.md#capture-each-run](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#capture-each-run) · planned · guided · procedure · Redirect the streams and save the status before printing either file.
- **[Expected](plan.ncl)** · `TOOL@TOPIC:devshell//nix` · No mapped check
  - Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Use the platform guide and TA installation help.
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Refer unresolved installs to staff and let students trace on paper.
  - Incidental use · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Practice · [W1 lab · labs/lab-01/lab/exercises/exercise-01/README.md#repeat-or-recover](../../../../labs/lab-01/lab/exercises/exercise-01/README.md#repeat-or-recover) · planned · guided · procedure · Reactivate the locked shell in a fresh terminal.
- **[Expected](plan.ncl)** · `TOOL@TOPIC:python//python-interpreter` · No mapped check
  - Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Use the platform guide and TA installation help.
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Refer unresolved installs to staff and let students trace on paper.
  - Incidental use · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · Collect the trace before revealing the worked output.
  - Incidental use · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Incidental use · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · Model immediate status capture.
  - Incidental use · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the patch, review checklist and reversal commands.
  - Incidental use · [W1 lab checkpoint · OP@LAB-01//EX-03//CHECK:classify//show](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Practice · [W1 lab · labs/lab-01/README.md#start-here](../../../../labs/lab-01/README.md#start-here) · planned · guided · procedure · Verify the selected executable and version and invoke the first case.
- **[Expected](plan.ncl)** · `TOOL@TOPIC:integration//git` · No mapped check
  - Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Use the platform guide and TA installation help.
  - Incidental use · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the patch, review checklist and reversal commands.
  - Practice · [W1 lab · labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline) · planned · guided · procedure · Reverse the staged patch and verify a clean checkout.
- **Unknown mapping** · `CMP:run-known-revision` · level unknown
  - Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Unknown mapping** · `CMP:explain-transformation` · level unknown
  - Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Additional** · `CONCEPT@TOPIC:database//current-state-and-event-history` · explain
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Additional** · `LVL@CMP:run-known-revision//identify-checkout/basic`
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
- **Additional** · `LVL@CMP:prepare-change//review-diff/basic`
  - Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
- **Incidental only** · `TOOL@TOPIC:integration//github`
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Use the platform guide and TA installation help.
- **Incidental only** · `TOOL@TOPIC:containers/storage//docker`
  - Incidental use · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · Refer unresolved installs to staff and let students trace on paper.

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Earlier in week** · `CONCEPT@TOPIC:database//current-state-and-event-history` · explain — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · [wiki/database.md#latest-accepted-update](../../../../wiki/database.md#latest-accepted-update)
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Earlier in week** · `CONCEPT@TOPIC:python//dictionary` · apply — Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Earlier in week** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Earlier in week** · `LVL@CMP:explain-transformation//predict-values/basic` — Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Earlier in week** · `CONCEPT@TOPIC:shell//shell-session` · apply — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
- **Earlier in week** · `CONCEPT@TOPIC:shell//path` · apply — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
- **Earlier in week** · `CONCEPT@TOPIC:devshell//devshell` · apply — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
- **Earlier in week** · `LVL@CMP:run-known-revision//start-and-check/basic` — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Order unknown — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
- **Earlier in week** · `LVL@CMP:run-known-revision//identify-checkout/basic` — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
- **Earlier in week** · `CONCEPT@TOPIC:shell//shell-session` · apply — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
- **Earlier in week** · `CONCEPT@TOPIC:shell//path` · apply — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
- **Earlier in week** · `CONCEPT@TOPIC:devshell//devshell` · apply — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
- **Earlier in week** · `LVL@CMP:run-known-revision//start-and-check/basic` — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Order unknown — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
- **Earlier in week** · `CONCEPT@TOPIC:shell//shell-session` · apply — Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
- **Earlier in week** · `CONCEPT@TOPIC:shell//path` · apply — Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
- **Earlier in week** · `CONCEPT@TOPIC:devshell//devshell` · apply — Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
- **Earlier in week** · `LVL@CMP:run-known-revision//start-and-check/basic` — Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.
  - Order unknown — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
- **Earlier in week** · `CONCEPT@TOPIC:python//dictionary` · apply — Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
- **Earlier in week** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
- **Earlier in week** · `LVL@CMP:explain-transformation//predict-values/basic` — Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.
- **Earlier in week** · `CONCEPT@TOPIC:python//dictionary` · apply — Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
- **Earlier in week** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
- **Earlier in week** · `LVL@CMP:explain-transformation//predict-values/basic` — Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.
- **Earlier in week** · `CONCEPT@TOPIC:shell//standard-streams` · apply — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
- **Earlier in week** · `CONCEPT@TOPIC:shell//exit-status` · apply — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
- **Earlier in week** · `LVL@CMP:run-known-revision//start-and-check/basic` — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
  - Order unknown — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:recover//recover](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Refer unresolved installs to staff and let students trace on paper.<br>Check · [W1 lab checkpoint · OP@LAB-01//EX-01//CHECK:restart//show](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Earlier in week** · `CONCEPT@TOPIC:shell//standard-streams` · apply — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
- **Earlier in week** · `CONCEPT@TOPIC:shell//exit-status` · apply — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.
- **Earlier in week** · `LVL@CMP:run-known-revision//interpret-run/basic` — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.
- **Earlier in week** · `LVL@CMP:prepare-change//review-diff/basic` — Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
- **Earlier in week** · `CONCEPT@TOPIC:shell//standard-streams` · apply — Check · [W1 lab checkpoint · OP@LAB-01//EX-03//CHECK:classify//show](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
- **Earlier in week** · `CONCEPT@TOPIC:shell//exit-status` · apply — Check · [W1 lab checkpoint · OP@LAB-01//EX-03//CHECK:classify//show](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Model immediate status capture.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
- **Earlier in week** · `LVL@CMP:run-known-revision//interpret-run/basic` — Check · [W1 lab checkpoint · OP@LAB-01//EX-03//CHECK:classify//show](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
- **Unknown timing** · `TOOL@TOPIC:shell//terminal-and-shell` — Practice · [W1 lab · labs/lab-01/lab/exercises/exercise-03/README.md#capture-each-run](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#capture-each-run) · planned · guided · procedure · Redirect the streams and save the status before printing either file.
  - Order unknown — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
- **Unknown timing** · `TOOL@TOPIC:devshell//nix` — Practice · [W1 lab · labs/lab-01/lab/exercises/exercise-01/README.md#repeat-or-recover](../../../../labs/lab-01/lab/exercises/exercise-01/README.md#repeat-or-recover) · planned · guided · procedure · Reactivate the locked shell in a fresh terminal.
  - Order unknown — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
- **Unknown timing** · `TOOL@TOPIC:python//python-interpreter` — Practice · [W1 lab · labs/lab-01/README.md#start-here](../../../../labs/lab-01/README.md#start-here) · planned · guided · procedure · Verify the selected executable and version and invoke the first case.
  - Order unknown — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.
- **Unknown timing** · `TOOL@TOPIC:integration//git` — Practice · [W1 lab · labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline) · planned · guided · procedure · Reverse the staged patch and verify a clean checkout.
  - Order unknown — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.

## Curriculum inventory

Assume prior programming only.
Model Bash lookup and dictionary assignment before practice.
Supply a platform guide, release SHA, fork URL, locked shell, tally, capture commands and reversible change.
Staff guide installation and patch application.
A blocked learner may trace on paper or observe a partner while awaiting a local retry.

## Weekly learning outcomes

These actions come from scheduled student practice.
The levels describe the task with the available help.
See [course progression](../../../curriculum/progression.md) for introductions, prerequisites and checks.

| Performance                                                                                               | Level | Support | What students practise                                                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------------------- | ----- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Predict values around an operation](../../../competencies/cmp/explain-transformation.md)                 | Basic | Guided  | Trace a switch from B to A on paper.<br>Predict both writes to Ana’s key and compare the first and switch runs.                                                                                                                                                        |
| [Start a repeatable smoke check](../../../competencies/cmp/run-known-revision.md)                         | Basic | Guided  | Fork the release, verify a clean clone, activate the shell and run the first vote.<br>Repeat activation in a fresh terminal and record recovery and Docker availability separately.<br>Capture a working switch and a missing script with separate streams and status. |
| [Match a checkout to the requested revision](../../../competencies/cmp/run-known-revision.md)             | Basic | Guided  | Fork the release, verify a clean clone, activate the shell and run the first vote.                                                                                                                                                                                     |
| [Distinguish a startup failure from an incorrect result](../../../competencies/cmp/run-known-revision.md) | Basic | Guided  | Review the staged change, compare both cases and reverse the patch.                                                                                                                                                                                                    |
| [Justify the final staged change](../../../competencies/cmp/prepare-change.md)                            | Basic | Guided  | Review the staged change, compare both cases and reverse the patch.                                                                                                                                                                                                    |

| Knowledge                                                                                                        | Action | Support | What students practise                                                                        |
| ---------------------------------------------------------------------------------------------------------------- | ------ | ------- | --------------------------------------------------------------------------------------------- |
| [Python dictionary](../../../../wiki/python.md#dictionary)                                                       | apply  | Guided  | Trace a switch from B to A on paper.                                                          |
| [The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update) | apply  | Guided  | Trace a switch from B to A on paper.                                                          |
| [Shell sessions](../../../../wiki/shell.md#shell-sessions)                                                       | apply  | Guided  | Fork the release, verify a clean clone, activate the shell and run the first vote.            |
| [PATH](../../../../wiki/shell.md#path)                                                                           | apply  | Guided  | Fork the release, verify a clean clone, activate the shell and run the first vote.            |
| [Nix devShell](../../../../wiki/devshell.md#compare-command-lookup)                                              | apply  | Guided  | Fork the release, verify a clean clone, activate the shell and run the first vote.            |
| [Shell sessions](../../../../wiki/shell.md#shell-sessions)                                                       | apply  | Guided  | Repeat activation in a fresh terminal and record recovery and Docker availability separately. |
| [PATH](../../../../wiki/shell.md#path)                                                                           | apply  | Guided  | Repeat activation in a fresh terminal and record recovery and Docker availability separately. |
| [Nix devShell](../../../../wiki/devshell.md#compare-command-lookup)                                              | apply  | Guided  | Repeat activation in a fresh terminal and record recovery and Docker availability separately. |
| [Python dictionary](../../../../wiki/python.md#dictionary)                                                       | apply  | Guided  | Predict both writes to Ana’s key and compare the first and switch runs.                       |
| [The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update) | apply  | Guided  | Predict both writes to Ana’s key and compare the first and switch runs.                       |
| [Standard output and standard error](../../../../wiki/shell.md#standard-streams)                                 | apply  | Guided  | Capture a working switch and a missing script with separate streams and status.               |
| [Exit status](../../../../wiki/shell.md#exit-status)                                                             | apply  | Guided  | Capture a working switch and a missing script with separate streams and status.               |
| [Standard output and standard error](../../../../wiki/shell.md#standard-streams)                                 | apply  | Guided  | Review the staged change, compare both cases and reverse the patch.                           |
| [Exit status](../../../../wiki/shell.md#exit-status)                                                             | apply  | Guided  | Review the staged change, compare both cases and reverse the patch.                           |

## Instructor guide

Reserve 65 minutes for checkout and 45 for recovery under the [setup allocation](../../../course-decisions/cdr/allocate-lab-time.md).
Lab 0 shares that allowance.
Protect 25 minutes for Python and 45 for diagnosis, review and reset.
Allow 180 minutes for the 3 exercises.
Record setup and recovery time separately per machine.
Check the platform guide, download delays and concurrent support demand before release.
These allocations remain estimates.

### Lecture activities · 90 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                  | Support and pilot notes                                                                                                        |
| ------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
|      15 | **Staff demonstration** · predict-latest-choice — Model the latest-choice rule with two votes by one voter.<br>**Student decisions** · None<br>**Expected results** · One entry survives with B.                                                                                 | Model a trace row before and after the overwrite.<br>**Supplied choices** · A then B for Ana                                   |
|      20 | **Student practice** · dict-prediction — Trace a switch from B to A on paper.<br>**Student decisions** · Which value survives?<br>**Expected results** · A replaces B without adding a voter.                                                                                    | Supply the loop and blank trace rows.<br>**Supplied choices** · One key and two writes                                         |
|      30 | **Staff demonstration** · shell-versus-host — Compare command lookup before and after activation and capture a missing script.<br>**Student decisions** · None<br>**Expected results** · The selected Python can change and a missing script produces a diagnostic and status 2. | Project both paths and the status immediately after each command.<br>**Supplied choices** · Host terminal and locked lab shell |
|      25 | **Staff demonstration** · fresh-checkout — Demonstrate the clean switch and contrast the changed result with the missing file.<br>**Student decisions** · None<br>**Expected results** · A completed run can return zero with the wrong choice.                                  | Show both streams and reset the change in view.<br>**Supplied choices** · Clean clone, release SHA and supplied patch          |

### 1. Check your development environment · 110 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                | Support and pilot notes                                                                                                                   |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
|      65 | **Student practice** · [EX@LAB-01//EX-01 · 1. Check your development environment](brief.md#exlab-01ex-01) · ACT@LAB-01//EX-01//checkout — Fork the release, verify a clean clone, activate the shell and run the first vote.<br>**Student decisions** · Does the checkout match and which interpreter ran?<br>**Expected results** · Local path, matching SHA, Bash version, Python paths and first tally with status.                         | Use the platform guide and TA installation help.<br>**Supplied choices** · Release SHA, clone URL and commands                            |
|      45 | **Student practice** · [EX@LAB-01//EX-01 · 1. Check your development environment](brief.md#exlab-01ex-01) · ACT@LAB-01//EX-01//recover — Repeat activation in a fresh terminal and record recovery and Docker availability separately.<br>**Student decisions** · Which steps still fail locally after help?<br>**Expected results** · Individual retry or open blocker, time, partner-only steps and separate client and server observations. | Refer unresolved installs to staff and let students trace on paper.<br>**Supplied choices** · Repeat commands and a separate Docker probe |

**Exercise criteria**

- Show Bash, matching interpreter paths and the first A with status zero after reactivation.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Can you repeat the first vote locally and show how you know which shell and Python ran?

**Question 1**

**Demonstration** · CHECK@LAB-01//EX-01//restart · Guidance · guided

**Expected outcome**

Show Bash, matching interpreter paths and the first A with status zero after reactivation.

**TA instructions**

Ask for the student’s own run before offering the hint and record any assistance.

**Hint on request**

Compare command lookup with LAB_PYTHON.

**Limitations**

A partner run leaves local setup unresolved and this smoke check exercises only one vote.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Can you repeat the first vote locally and show how you know which shell and Python ran?
   Show Bash, matching interpreter paths and the first A with status zero after reactivation. · CONCEPT@TOPIC:shell//shell-session (apply) · CONCEPT@TOPIC:shell//path (apply) · CONCEPT@TOPIC:devshell//devshell (apply) · LVL@CMP:run-known-revision//start-and-check/basic

### 2. Run the vote counter · 25 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                        | Support and pilot notes                                                                                                     |
| ------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
|      25 | **Student practice** · [EX@LAB-01//EX-02 · 2. Run the vote counter](brief.md#exlab-01ex-02) · ACT@LAB-01//EX-02//trace — Predict both writes to Ana’s key and compare the first and switch runs.<br>**Student decisions** · Which write survives and why does the total stay one?<br>**Expected results** · Before and after values, key count, predictions and both observed tallies. | Collect the trace before revealing the worked output.<br>**Supplied choices** · Marked dictionary update and ordered inputs |

**Exercise criteria**

- Trace A to B at the same key and explain why A falls to zero while B rises to one.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. What happens to Ana’s entry and both counts on the second assignment?

**Question 1**

**Demonstration** · CHECK@LAB-01//EX-02//overwrite · Guidance · guided

**Expected outcome**

Trace A to B at the same key and explain why A falls to zero while B rises to one.

**TA instructions**

Ask for the student’s own run before offering the hint and record any assistance.

**Hint on request**

Count distinct keys after each assignment.

**Limitations**

One voter leaves interactions between voters untested.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. What happens to Ana’s entry and both counts on the second assignment?
   Trace A to B at the same key and explain why A falls to zero while B rises to one. · CONCEPT@TOPIC:python//dictionary (apply) · PRIN@TOPIC:database//latest-accepted-update (apply) · LVL@CMP:explain-transformation//predict-values/basic

### 3. Diagnose a failed run · 45 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                 | Support and pilot notes                                                                                                    |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
|      15 | **Student practice** · [EX@LAB-01//EX-03 · 3. Diagnose a failed run](brief.md#exlab-01ex-03) · ACT@LAB-01//EX-03//capture — Capture a working switch and a missing script with separate streams and status.<br>**Student decisions** · Did the script run?<br>**Expected results** · Two labelled transcripts and a successful filename correction.                                                                                                             | Model immediate status capture.<br>**Supplied choices** · Bash function and missing filename                               |
|      30 | **Student practice** · [EX@LAB-01//EX-03 · 3. Diagnose a failed run](brief.md#exlab-01ex-03) · ACT@LAB-01//EX-03//compare — Review the staged change, compare both cases and reverse the patch.<br>After ACT@LAB-01//EX-03//capture<br>**Student decisions** · Which result violates the rule despite success and what belongs in the diff?<br>**Expected results** · Staged update excluding logs, wrong counts, status, diagnostic comparison and restored B. | Supply the patch, review checklist and reversal commands.<br>**Supplied choices** · Working baseline and first-write patch |

**Exercise criteria**

- Use empty stdout, the missing file diagnostic and status 2 versus stale A on stdout, empty stderr and status 0 when B was required.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Which run failed to start the script and which completed with a wrong tally?

**Question 1**

**Demonstration** · CHECK@LAB-01//EX-03//classify · Guidance · guided

**Expected outcome**

Use empty stdout, the missing file diagnostic and status 2 versus stale A on stdout, empty stderr and status 0 when B was required.

**TA instructions**

Ask for the student’s own run before offering the hint and record any assistance.

**Hint on request**

Compare the same switch with the clean run.

**Limitations**

Supplied probes leave independent probe selection and repair design untested.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Which run failed to start the script and which completed with a wrong tally?
   Use empty stdout, the missing file diagnostic and status 2 versus stale A on stdout, empty stderr and status 0 when B was required. · CONCEPT@TOPIC:shell//standard-streams (apply) · CONCEPT@TOPIC:shell//exit-status (apply) · LVL@CMP:run-known-revision//interpret-run/basic

## Teaching links

Demonstrations show what a prompt asks for.
Actual performance and help received can vary.
Unlisted items have unknown coverage.

| Source                         | Role                   | Item                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------ | ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lecture                        | Exposure               | [CMP:run-known-revision · Run a known revision](../../../competencies/cmp/run-known-revision.md)<br>[CMP:explain-transformation · Explain how code transforms an input](../../../competencies/cmp/explain-transformation.md)                                                                                                                                                                                                                 |
| predict-latest-choice          | 1. Exposure            | [CONCEPT@TOPIC:database//current-state-and-event-history · Current state and event history](../../../../wiki/database.md#current-state-and-event-history)                                                                                                                                                                                                                                                                                    |
| predict-latest-choice          | 2. Exposure            | [CONCEPT@TOPIC:python//dictionary · Python dictionary](../../../../wiki/python.md#dictionary)                                                                                                                                                                                                                                                                                                                                                |
| predict-latest-choice          | 2. Exposure            | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                                                                                                                                               |
| predict-latest-choice          | 2. Exposure            | [LVL@CMP:explain-transformation//predict-values/basic · Explain how code transforms an input (predict-values/basic)](../../../competencies/cmp/explain-transformation.md)                                                                                                                                                                                                                                                                    |
| dict-prediction                | 1. Guided practice     | [CONCEPT@TOPIC:python//dictionary · Python dictionary](../../../../wiki/python.md#dictionary)                                                                                                                                                                                                                                                                                                                                                |
| dict-prediction                | 1. Guided practice     | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                                                                                                                                               |
| dict-prediction                | 1. Guided practice     | [LVL@CMP:explain-transformation//predict-values/basic · Explain how code transforms an input (predict-values/basic)](../../../competencies/cmp/explain-transformation.md)                                                                                                                                                                                                                                                                    |
| shell-versus-host              | 1. Exposure            | [CONCEPT@TOPIC:shell//shell-session · Shell sessions](../../../../wiki/shell.md#shell-sessions)                                                                                                                                                                                                                                                                                                                                              |
| shell-versus-host              | 1. Exposure            | [CONCEPT@TOPIC:shell//path · PATH](../../../../wiki/shell.md#path)                                                                                                                                                                                                                                                                                                                                                                           |
| shell-versus-host              | 1. Exposure            | [CONCEPT@TOPIC:devshell//devshell · Nix devShell](../../../../wiki/devshell.md#compare-command-lookup)                                                                                                                                                                                                                                                                                                                                       |
| shell-versus-host              | 1. Exposure            | [CONCEPT@TOPIC:shell//standard-streams · Standard output and standard error](../../../../wiki/shell.md#standard-streams)                                                                                                                                                                                                                                                                                                                     |
| shell-versus-host              | 1. Exposure            | [CONCEPT@TOPIC:shell//exit-status · Exit status](../../../../wiki/shell.md#exit-status)                                                                                                                                                                                                                                                                                                                                                      |
| shell-versus-host              | 1. Exposure            | [LVL@CMP:run-known-revision//interpret-run/basic · Run a known revision (interpret-run/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                              |
| fresh-checkout                 | 1. Exposure            | [LVL@CMP:run-known-revision//identify-checkout/basic · Run a known revision (identify-checkout/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                      |
| fresh-checkout                 | 1. Exposure            | [LVL@CMP:prepare-change//review-diff/basic · Prepare a focused change for review (review-diff/basic)](../../../competencies/cmp/prepare-change.md)                                                                                                                                                                                                                                                                                           |
| fresh-checkout                 | 2. Exposure            | [CONCEPT@TOPIC:shell//standard-streams · Standard output and standard error](../../../../wiki/shell.md#standard-streams)                                                                                                                                                                                                                                                                                                                     |
| fresh-checkout                 | 2. Exposure            | [CONCEPT@TOPIC:shell//exit-status · Exit status](../../../../wiki/shell.md#exit-status)                                                                                                                                                                                                                                                                                                                                                      |
| fresh-checkout                 | 2. Exposure            | [LVL@CMP:run-known-revision//start-and-check/basic · Run a known revision (start-and-check/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                          |
| ACT@LAB-01//EX-01//checkout    | 1. Guided practice     | [CONCEPT@TOPIC:shell//shell-session · Shell sessions](../../../../wiki/shell.md#shell-sessions)                                                                                                                                                                                                                                                                                                                                              |
| ACT@LAB-01//EX-01//checkout    | 1. Guided practice     | [CONCEPT@TOPIC:shell//path · PATH](../../../../wiki/shell.md#path)                                                                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-01//EX-01//checkout    | 1. Guided practice     | [CONCEPT@TOPIC:devshell//devshell · Nix devShell](../../../../wiki/devshell.md#compare-command-lookup)                                                                                                                                                                                                                                                                                                                                       |
| ACT@LAB-01//EX-01//checkout    | 1. Guided practice     | [LVL@CMP:run-known-revision//start-and-check/basic · Run a known revision (start-and-check/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                          |
| ACT@LAB-01//EX-01//checkout    | 1. Guided practice     | [LVL@CMP:run-known-revision//identify-checkout/basic · Run a known revision (identify-checkout/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                      |
| ACT@LAB-01//EX-01//recover     | 1. Guided practice     | [CONCEPT@TOPIC:shell//shell-session · Shell sessions](../../../../wiki/shell.md#shell-sessions)                                                                                                                                                                                                                                                                                                                                              |
| ACT@LAB-01//EX-01//recover     | 1. Guided practice     | [CONCEPT@TOPIC:shell//path · PATH](../../../../wiki/shell.md#path)                                                                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-01//EX-01//recover     | 1. Guided practice     | [CONCEPT@TOPIC:devshell//devshell · Nix devShell](../../../../wiki/devshell.md#compare-command-lookup)                                                                                                                                                                                                                                                                                                                                       |
| ACT@LAB-01//EX-01//recover     | 1. Guided practice     | [LVL@CMP:run-known-revision//start-and-check/basic · Run a known revision (start-and-check/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                          |
| ACT@LAB-01//EX-02//trace       | 1. Guided practice     | [CONCEPT@TOPIC:python//dictionary · Python dictionary](../../../../wiki/python.md#dictionary)                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-01//EX-02//trace       | 1. Guided practice     | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                                                                                                                                               |
| ACT@LAB-01//EX-02//trace       | 1. Guided practice     | [LVL@CMP:explain-transformation//predict-values/basic · Explain how code transforms an input (predict-values/basic)](../../../competencies/cmp/explain-transformation.md)                                                                                                                                                                                                                                                                    |
| ACT@LAB-01//EX-03//capture     | 1. Guided practice     | [CONCEPT@TOPIC:shell//standard-streams · Standard output and standard error](../../../../wiki/shell.md#standard-streams)                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-01//EX-03//capture     | 1. Guided practice     | [CONCEPT@TOPIC:shell//exit-status · Exit status](../../../../wiki/shell.md#exit-status)                                                                                                                                                                                                                                                                                                                                                      |
| ACT@LAB-01//EX-03//capture     | 1. Guided practice     | [LVL@CMP:run-known-revision//start-and-check/basic · Run a known revision (start-and-check/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                          |
| ACT@LAB-01//EX-03//compare     | 1. Guided practice     | [CONCEPT@TOPIC:shell//standard-streams · Standard output and standard error](../../../../wiki/shell.md#standard-streams)                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-01//EX-03//compare     | 1. Guided practice     | [CONCEPT@TOPIC:shell//exit-status · Exit status](../../../../wiki/shell.md#exit-status)                                                                                                                                                                                                                                                                                                                                                      |
| ACT@LAB-01//EX-03//compare     | 1. Guided practice     | [LVL@CMP:run-known-revision//interpret-run/basic · Run a known revision (interpret-run/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                              |
| ACT@LAB-01//EX-03//compare     | 1. Guided practice     | [LVL@CMP:prepare-change//review-diff/basic · Prepare a focused change for review (review-diff/basic)](../../../competencies/cmp/prepare-change.md)                                                                                                                                                                                                                                                                                           |
| CHECK@LAB-01//EX-01//restart   | Demonstration (guided) | [CONCEPT@TOPIC:shell//shell-session · Shell sessions](../../../../wiki/shell.md#shell-sessions)<br>[CONCEPT@TOPIC:shell//path · PATH](../../../../wiki/shell.md#path)<br>[CONCEPT@TOPIC:devshell//devshell · Nix devShell](../../../../wiki/devshell.md#compare-command-lookup)<br>[LVL@CMP:run-known-revision//start-and-check/basic · Run a known revision (start-and-check/basic)](../../../competencies/cmp/run-known-revision.md)       |
| CHECK@LAB-01//EX-02//overwrite | Demonstration (guided) | [CONCEPT@TOPIC:python//dictionary · Python dictionary](../../../../wiki/python.md#dictionary)<br>[PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)<br>[LVL@CMP:explain-transformation//predict-values/basic · Explain how code transforms an input (predict-values/basic)](../../../competencies/cmp/explain-transformation.md) |
| CHECK@LAB-01//EX-03//classify  | Demonstration (guided) | [CONCEPT@TOPIC:shell//standard-streams · Standard output and standard error](../../../../wiki/shell.md#standard-streams)<br>[CONCEPT@TOPIC:shell//exit-status · Exit status](../../../../wiki/shell.md#exit-status)<br>[LVL@CMP:run-known-revision//interpret-run/basic · Run a known revision (interpret-run/basic)](../../../competencies/cmp/run-known-revision.md)                                                                       |

## Operations and tools

Each row shows one expected path.
Students may take another path.
Results describe what to look for.
Only tools identified in the pilot or its linked instructions are named.

| Activity                    | Operations and tools                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| predict-latest-choice       | OP@PLAN-01//ACT:predict-latest-choice//history · Draw both events beside the single current entry. The history retains A and B while the current value is B. (Exposure · No tools)<br>OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · Model the latest-choice rule with two votes by one voter. One entry survives with B. (Exposure · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| dict-prediction             | OP@PLAN-01//ACT:dict-prediction//dict-prediction · Trace a switch from B to A on paper. A replaces B without adding a voter. (Guided practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| shell-versus-host           | OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · Compare command lookup before and after activation and capture a missing script. The selected Python can change and a missing script produces a diagnostic and status 2. (Exposure · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:devshell//nix · Nix](../../../../wiki/devshell.md#nix), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| fresh-checkout              | OP@PLAN-01//ACT:fresh-checkout//verify-source · Compare the checkout path and SHA with the release, then show the staged tally change and excluded logs. The revision matches but the staged edit changes the code that runs. (Exposure · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git))<br>OP@PLAN-01//ACT:fresh-checkout//fresh-checkout · Demonstrate the clean switch and contrast the changed result with the missing file. A completed run can return zero with the wrong choice. (Exposure · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:devshell//nix · Nix](../../../../wiki/devshell.md#nix), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git)) |
| ACT@LAB-01//EX-01//checkout | OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. Local path, matching SHA, Bash version, Python paths and first tally with status. (Guided practice · [TOOL@TOPIC:integration//github · GitHub](../../../../wiki/integration.md#github), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:devshell//nix · Nix](../../../../wiki/devshell.md#nix), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-01//EX-01//recover  | OP@LAB-01//EX-01//ACT:recover//recover · Repeat activation in a fresh terminal and record recovery and Docker availability separately. Individual retry or open blocker, time, partner-only steps and separate client and server observations. (Guided practice · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:devshell//nix · Nix](../../../../wiki/devshell.md#nix), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:containers/storage//docker · Docker](../../../../wiki/containers/storage.md#docker))                                                                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-01//EX-02//trace    | OP@LAB-01//EX-02//ACT:trace//trace · Predict both writes to Ana’s key and compare the first and switch runs. Before and after values, key count, predictions and both observed tallies. (Guided practice · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ACT@LAB-01//EX-03//capture  | OP@LAB-01//EX-03//ACT:capture//capture · Capture a working switch and a missing script with separate streams and status. Two labelled transcripts and a successful filename correction. (Guided practice · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ACT@LAB-01//EX-03//compare  | OP@LAB-01//EX-03//ACT:compare//compare · Review the staged change, compare both cases and reverse the patch. Staged update excluding logs, wrong counts, status, diagnostic comparison and restored B. (Guided practice · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

## Assessment coverage

All three demonstrations are guided practice with no points.
Record individual retries, unresolved blockers and partner-only steps separately.
A passing switch leaves other voters and independent troubleshooting untested.

Levels describe what the prompt can reveal.
Individual attainment depends on the response and help received.

| Check                                          | What to check                                                                                                                       | Guidance and limits                                                                                | Indicator levels                                                |
| ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| Demonstration · CHECK@LAB-01//EX-01//restart   | Show Bash, matching interpreter paths and the first A with status zero after reactivation.                                          | guided · A partner run leaves local setup unresolved and this smoke check exercises only one vote. | Can assess LVL@CMP:run-known-revision//start-and-check/basic    |
| Demonstration · CHECK@LAB-01//EX-02//overwrite | Trace A to B at the same key and explain why A falls to zero while B rises to one.                                                  | guided · One voter leaves interactions between voters untested.                                    | Can assess LVL@CMP:explain-transformation//predict-values/basic |
| Demonstration · CHECK@LAB-01//EX-03//classify  | Use empty stdout, the missing file diagnostic and status 2 versus stale A on stdout, empty stderr and status 0 when B was required. | guided · Supplied probes leave independent probe selection and repair design untested.             | Can assess LVL@CMP:run-known-revision//interpret-run/basic      |
