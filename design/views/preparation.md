<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-*/plan.ncl, design/assumptions/coverage.ncl, design/curriculum/prerequisites.ncl, labs/lab-*/lab/lab.ncl or their imports instead.
Regenerate with render_preparation.py.
-->

# What preparation precedes each demand?

Start with the week of the exercise or check.
Follow the numbered opportunities to inspect the source, action and help available.
Take unresolved assessment paths to [TASK-192](../../backlog/tasks/task-192%20-%20Verify-preparation-evidence-through-assessment-demands-across-weeks.md) with the [evidence review](../curriculum/reviews/README.md).

## How to read the findings

- **Verified gaps** count only Missing or Late results in the planned exercise review.
  Every week through use must explicitly review the item.
  A partial review leaves earlier coverage unknown.
- **Exercise entry** precedes the first activity.
  A step can rely on an earlier operation within that activity.
  A sibling exercise in the same lab may be skipped.
  Its teaching appears only for context.
  Numbers follow lecture then lab order, with #0 for the lecture summary.
  Covered means an earlier introduction or practice was mapped.
- **Demand paths** start at a specific use.
  Arrows follow indirect prerequisites.
  First introduction gives the earliest recorded week in the same evidence stream, including ties.
  Earlier introduction includes demonstrations.
  Suitable preparation also depends on the required performance, decision and guidance.
  A match marks a suitable earlier opportunity.
- **Incomplete evidence** leaves a demand unknown.
  Check for missing mappings, uncertain order, unspecified support or unresolved requirements.
  Only a before-session reading deadline guarantees precedence over the opening quiz.
  Planned and authored opportunities stay separate.
  Neither proves mastery.
- **Entry assumptions** record expected background.
  They supply no teaching evidence.
  [Introduction-only warnings](#introduction-only-warnings) flag items without mapped use in that stream.

|           Week | Verified gaps | Exercise findings | Incomplete paths | All demand paths |
| -------------: | ------------: | ----------------: | ---------------: | ---------------: |
|   [1](#week-1) |             0 |                 1 |               58 |               58 |
|   [2](#week-2) |             0 |                 8 |               64 |               64 |
|   [3](#week-3) |             0 |                 5 |               74 |               74 |
|   [4](#week-4) |             0 |                 5 |               51 |               51 |
|   [5](#week-5) |             0 |                 0 |               10 |               10 |
|   [6](#week-6) |             0 |                 0 |                8 |                8 |
|   [7](#week-7) |             0 |                10 |               71 |               71 |
|   [8](#week-8) |             0 |                 0 |                7 |                9 |
|   [9](#week-9) |             0 |                 0 |                8 |                8 |
| [10](#week-10) |             0 |                 0 |                8 |                8 |
| [11](#week-11) |             0 |                 0 |                2 |                2 |

## Week 1

[Weekly evidence](../plans/plan/PLAN-01/evidence.md)

### Entry assumptions

- Prior C and Java programming experience · Running Java programs is expected background.
  No Python fluency or measured setup proficiency follows. · design/curriculum/overview.md#L179-L185

### Exercise entry and step assumptions

- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//docker-version · assume (guided)
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)

### Demand paths

- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//predict-latest-choice · activity predict-latest-choice · operation OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · introduce · performance unknown · guidance unknown · Model a trace row before and after the overwrite. · instructor demonstration · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · CONCEPT@TOPIC:python//dictionary · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//dict-prediction · activity dict-prediction · operation OP@PLAN-01//ACT:dict-prediction//dict-prediction · practise · performance unknown · guidance guided · Supply the loop and blank trace rows. · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [8](#opportunity-8) · Later [47](#opportunity-47)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//dict-prediction · activity dict-prediction · operation OP@PLAN-01//ACT:dict-prediction//dict-prediction · practise · performance unknown · guidance guided · Supply the loop and blank trace rows. · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9) · Later [48](#opportunity-48), [87](#opportunity-87), [217](#opportunity-217), [219](#opportunity-219), [245](#opportunity-245), [292](#opportunity-292)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//dict-prediction · activity dict-prediction · operation OP@PLAN-01//ACT:dict-prediction//dict-prediction · practise · performance unknown · guidance guided · Supply the loop and blank trace rows. · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · LVL@CMP:explain-transformation//predict-values/basic · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//dict-prediction · activity dict-prediction · operation OP@PLAN-01//ACT:dict-prediction//dict-prediction · practise · performance unknown · guidance guided · Supply the loop and blank trace rows. · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [10](#opportunity-10) · Later [49](#opportunity-49)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//run-command/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//activate-shell/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Later [40](#opportunity-40)
- **Direct · unknown** · planned · TOOL@TOPIC:devshell//nix · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//activate-shell/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Later [41](#opportunity-41)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//verify-runtime/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:python//python-interpreter · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//verify-runtime/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//shell-session · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [14](#opportunity-14) · Later [42](#opportunity-42)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//path · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [15](#opportunity-15) · Later [43](#opportunity-43)
- **Direct · unknown** · planned · CONCEPT@TOPIC:devshell//devshell · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [16](#opportunity-16) · Later [44](#opportunity-44)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//run-command/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//activate-shell/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [45](#opportunity-45)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//verify-runtime/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//start-and-check/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [24](#opportunity-24) · Later [46](#opportunity-46) · Order unknown [54](#opportunity-54)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//identify-checkout/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [20](#opportunity-20) · Later [108](#opportunity-108), [175](#opportunity-175)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//docker-version · assume · requires · LVL@CMP:run-known-revision//run-command/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [25](#opportunity-25)
- **Direct · unknown** · planned · TOOL@TOPIC:containers/storage//docker · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//docker-version · practise · practises · LVL@CMP:run-known-revision//read-docker-version/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//run-command/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//docker-version · assume · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [33](#opportunity-33)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//read-docker-version/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//docker-version · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · practises · LVL@CMP:run-known-revision//activate-shell/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [26](#opportunity-26)
- **Direct · unknown** · planned · TOOL@TOPIC:devshell//nix · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · practises · LVL@CMP:run-known-revision//activate-shell/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [27](#opportunity-27)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//shell-session · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [14](#opportunity-14), [30](#opportunity-30)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//path · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [15](#opportunity-15), [31](#opportunity-31)
- **Direct · unknown** · planned · CONCEPT@TOPIC:devshell//devshell · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [16](#opportunity-16), [32](#opportunity-32)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//activate-shell/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [34](#opportunity-34)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//start-and-check/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [24](#opportunity-24), [36](#opportunity-36) · Order unknown [54](#opportunity-54)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//shell-session · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-01//restart · operation OP@LAB-01//EX-01//CHECK:restart//show · check · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [14](#opportunity-14), [30](#opportunity-30), [42](#opportunity-42)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//path · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-01//restart · operation OP@LAB-01//EX-01//CHECK:restart//show · check · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [15](#opportunity-15), [31](#opportunity-31), [43](#opportunity-43)
- **Direct · unknown** · planned · CONCEPT@TOPIC:devshell//devshell · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-01//restart · operation OP@LAB-01//EX-01//CHECK:restart//show · check · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [16](#opportunity-16), [32](#opportunity-32), [44](#opportunity-44)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//verify-runtime/basic · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-01//restart · operation OP@LAB-01//EX-01//CHECK:restart//show · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [35](#opportunity-35)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//start-and-check/basic · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-01//restart · operation OP@LAB-01//EX-01//CHECK:restart//show · check · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [24](#opportunity-24), [36](#opportunity-36), [46](#opportunity-46) · Order unknown [54](#opportunity-54)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-01//restart · operation OP@LAB-01//EX-01//CHECK:restart//show · check · assesses · LVL@CMP:run-known-revision//verify-runtime/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [28](#opportunity-28)
- **Direct · unknown** · planned · TOOL@TOPIC:python//python-interpreter · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-01//restart · operation OP@LAB-01//EX-01//CHECK:restart//show · check · assesses · LVL@CMP:run-known-revision//verify-runtime/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [29](#opportunity-29)
- **Direct · unknown** · planned · CONCEPT@TOPIC:python//dictionary · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-01//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [8](#opportunity-8), [11](#opportunity-11)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-01//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12) · Later [87](#opportunity-87), [217](#opportunity-217), [219](#opportunity-219), [245](#opportunity-245), [292](#opportunity-292)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-01//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · LVL@CMP:explain-transformation//predict-values/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-01//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [10](#opportunity-10), [13](#opportunity-13)
- **Direct · unknown** · planned · CONCEPT@TOPIC:python//dictionary · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-02//overwrite · operation OP@LAB-01//EX-02//CHECK:overwrite//show · check · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [8](#opportunity-8), [11](#opportunity-11), [47](#opportunity-47)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-02//overwrite · operation OP@LAB-01//EX-02//CHECK:overwrite//show · check · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48) · Later [87](#opportunity-87), [217](#opportunity-217), [219](#opportunity-219), [245](#opportunity-245), [292](#opportunity-292)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-02//overwrite · operation OP@LAB-01//EX-02//CHECK:overwrite//show · check · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · LVL@CMP:explain-transformation//predict-values/basic · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-02//overwrite · operation OP@LAB-01//EX-02//CHECK:overwrite//show · check · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [10](#opportunity-10), [13](#opportunity-13), [49](#opportunity-49)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · practises · LVL@CMP:run-known-revision//capture-process/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//standard-streams · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [17](#opportunity-17), [22](#opportunity-22) · Later [55](#opportunity-55)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//exit-status · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [18](#opportunity-18), [23](#opportunity-23) · Later [56](#opportunity-56)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//capture-process/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//start-and-check/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [24](#opportunity-24) · Order unknown [36](#opportunity-36), [46](#opportunity-46)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//standard-streams · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-01//EX-03//ACT:compare//compare · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [17](#opportunity-17), [22](#opportunity-22), [51](#opportunity-51)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//exit-status · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-01//EX-03//ACT:compare//compare · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [18](#opportunity-18), [23](#opportunity-23), [52](#opportunity-52)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//interpret-run/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-01//EX-03//ACT:compare//compare · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [19](#opportunity-19)
- **Direct · unknown** · planned · LVL@CMP:prepare-change//review-diff/basic · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-01//EX-03//ACT:compare//compare · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [21](#opportunity-21) · Later [102](#opportunity-102)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//standard-streams · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-03//classify · operation OP@LAB-01//EX-03//CHECK:classify//show · check · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [17](#opportunity-17), [22](#opportunity-22), [51](#opportunity-51), [55](#opportunity-55)
- **Direct · unknown** · planned · CONCEPT@TOPIC:shell//exit-status · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-03//classify · operation OP@LAB-01//EX-03//CHECK:classify//show · check · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [18](#opportunity-18), [23](#opportunity-23), [52](#opportunity-52), [56](#opportunity-56)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//interpret-run/basic · [W1](../plans/plan/PLAN-01/README.md) · assessment · CHECK@LAB-01//EX-03//classify · operation OP@LAB-01//EX-03//CHECK:classify//show · check · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [19](#opportunity-19), [57](#opportunity-57)
- **Direct · unknown** · planned · CMP:run-known-revision · [W1](../plans/plan/PLAN-01/README.md) · software-project · 2026 expectations · timing unknown · practise · performance apply · guidance unknown · Verify a runnable foundation · Mocks allowed.
  Local smoke testing covers only the tested environment. · [runnable foundation](../external.md#runnable-foundation) · First introduction W1 · Prior introduction unknown · Preparation unknown · Order unknown [1](#opportunity-1)
- **Direct · unknown** · planned · TOOL@TOPIC:integration//github · [W1](../plans/plan/PLAN-01/README.md) · software-project · 2026 expectations · timing unknown · practise · performance apply · guidance unknown · Review a pull request · Each member must approve and comment.
  Guided patch review alone cannot establish comment quality. · [individual contributions](../external.md#individual-contributions) · First introduction — · Prior introduction unknown · Preparation unknown · Later [94](#opportunity-94), [114](#opportunity-114)

## Week 2

[Weekly evidence](../plans/plan/PLAN-02/evidence.md)

### Entry assumptions

- CMP:run-known-revision · Week 1 setup precedes local startup.
  Partner-assisted success does not verify individual readiness or revision selection. · design/plans/plan/PLAN-02/plan.ncl · requires (setup), lab

### Exercise entry and step assumptions

- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W2 #6 · ACT@LAB-02//EX-01//baseline · OP@LAB-02//EX-01//ACT:baseline//baseline · assume (guided)
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)
- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W2 #6 · EX@LAB-02//EX-01 · entry
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)
- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W2 #7 · ACT@LAB-02//EX-02//trace · OP@LAB-02//EX-02//ACT:trace//trace · assume (guided)
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)
- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W2 #7 · EX@LAB-02//EX-02 · entry
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)
- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W2 #8 · ACT@LAB-02//EX-03//review · OP@LAB-02//EX-03//ACT:review//review · assume (guided)
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)
- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W2 #8 · EX@LAB-02//EX-03 · entry
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)
- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W2 #9 · ACT@LAB-02//EX-04//staging · OP@LAB-02//EX-04//ACT:staging//staging · assume (guided)
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)
- **Covered** · LVL@CMP:run-known-revision//run-command/basic · W2 #9 · EX@LAB-02//EX-04 · entry
  - W1 #5 · ACT@LAB-01//EX-01//checkout · OP@LAB-01//EX-01//ACT:checkout//checkout · practice (guided)

### Demand paths

- **Direct · unknown** · planned · LVL@CMP:run-known-revision//identify-checkout/basic · [W2](../plans/plan/PLAN-02/README.md) · quiz · CHECK@QUIZ-02//q1 · operation OP@QUIZ-02//CHECK:q1//select · timing quiz-start · check · performance recognize · guidance independent · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [20](#opportunity-20), [37](#opportunity-37) · Later [108](#opportunity-108), [175](#opportunity-175)
- **Direct · unknown** · planned · LVL@CMP:prepare-change//review-diff/basic · [W2](../plans/plan/PLAN-02/README.md) · quiz · CHECK@QUIZ-02//q4 · operation OP@QUIZ-02//CHECK:q4//select · timing quiz-start · check · performance apply · guidance independent · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [21](#opportunity-21), [58](#opportunity-58) · Later [102](#opportunity-102)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//revision-identity · [W2](../plans/plan/PLAN-02/README.md) · quiz · CHECK@QUIZ-02//q5 · operation OP@QUIZ-02//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W2 · Prior introduction unknown · Preparation unknown · Later [65](#opportunity-65), [74](#opportunity-74), [81](#opportunity-81), [96](#opportunity-96), [106](#opportunity-106)
- **Indirect · unknown** · planned · CMP:verify-deployment · [W2](../plans/plan/PLAN-02/README.md) · lecture · PLAN-02/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:integration//revision-identity · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · First introduction W2 · Prior introduction unknown · Preparation unknown · Later [81](#opportunity-81), [96](#opportunity-96), [106](#opportunity-106) · Order unknown [65](#opportunity-65), [74](#opportunity-74)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//protected-merge · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//compare-direct-push · activity compare-direct-push · operation OP@PLAN-02//ACT:compare-direct-push//compare-direct-push · practise · performance unknown · guidance guided · Mark which steps require a second person. · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [69](#opportunity-69) · Later [97](#opportunity-97)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · assume · requires · LVL@CMP:run-known-revision//run-command/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [25](#opportunity-25)
- **Direct · unknown** · planned · TOOL@TOPIC:browser//browser · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · practises · LVL@CMP:trace-behavior//follow-links/basic · performance unknown · guidance guided · First introduction W2 × 2 · Introduced earlier · Preparation unknown · Earlier [66](#opportunity-66), [73](#opportunity-73) · Order unknown [86](#opportunity-86), [105](#opportunity-105)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//run-command/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · assume · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [33](#opportunity-33)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//revision-identity · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74) · Order unknown [96](#opportunity-96), [106](#opportunity-106)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//follow-links/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [67](#opportunity-67), [75](#opportunity-75) · Order unknown [89](#opportunity-89), [107](#opportunity-107)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//compare-release/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [176](#opportunity-176), [191](#opportunity-191)
- **Direct · unknown** · planned · LVL@CMP:reproduce-discrepancy//find-control/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//revision-identity · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-01//baseline · operation OP@LAB-02//EX-01//CHECK:baseline//show · check · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74), [81](#opportunity-81) · Order unknown [96](#opportunity-96), [106](#opportunity-106)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//compare-release/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-01//baseline · operation OP@LAB-02//EX-01//CHECK:baseline//show · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [83](#opportunity-83) · Later [176](#opportunity-176), [191](#opportunity-191)
- **Direct · unknown** · planned · LVL@CMP:reproduce-discrepancy//find-control/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-01//baseline · operation OP@LAB-02//EX-01//CHECK:baseline//show · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [84](#opportunity-84)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · assume · requires · LVL@CMP:run-known-revision//run-command/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [25](#opportunity-25)
- **Direct · unknown** · planned · TOOL@TOPIC:integration//git · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · practises · LVL@CMP:prepare-change//check-reversal/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:browser//browser · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · practises · LVL@CMP:trace-behavior//follow-links/basic · performance unknown · guidance guided · First introduction W2 × 2 · Introduced earlier · Preparation unknown · Earlier [66](#opportunity-66), [73](#opportunity-73) · Order unknown [80](#opportunity-80), [105](#opportunity-105)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//run-command/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · assume · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [33](#opportunity-33)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48) · Later [217](#opportunity-217), [219](#opportunity-219), [245](#opportunity-245), [292](#opportunity-292)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · LVL@CMP:prepare-change//check-reversal/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//follow-links/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [67](#opportunity-67), [75](#opportunity-75) · Order unknown [82](#opportunity-82), [107](#opportunity-107)
- **Direct · unknown** · planned · LVL@CMP:explain-transformation//check-execution/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:reproduce-discrepancy//replay-symptom/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//compare-trace/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [68](#opportunity-68) · Later [263](#opportunity-263)
- **Direct · unknown** · planned · LVL@CMP:explain-transformation//check-execution/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-02//trace · operation OP@LAB-02//EX-02//CHECK:trace//show · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [90](#opportunity-90)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//compare-trace/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-02//trace · operation OP@LAB-02//EX-02//CHECK:trace//show · check · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [68](#opportunity-68), [92](#opportunity-92) · Later [263](#opportunity-263)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · assume · requires · LVL@CMP:run-known-revision//run-command/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [25](#opportunity-25)
- **Direct · unknown** · planned · TOOL@TOPIC:integration//git · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · practises · LVL@CMP:prepare-change//stage-edits/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:integration//github · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · practises · LVL@CMP:prepare-change//review-pull-request/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:integration//github-actions · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · practises · LVL@CMP:interpret-ci-run//read-actions/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//run-command/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · assume · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [33](#opportunity-33)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//revision-identity · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74) · Order unknown [81](#opportunity-81), [106](#opportunity-106)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//protected-merge · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [69](#opportunity-69), [79](#opportunity-79)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//ci-outcome · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [70](#opportunity-70)
- **Direct · unknown** · planned · LVL@CMP:prepare-change//stage-edits/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:prepare-change//review-pull-request/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:interpret-ci-run//read-actions/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:prepare-change//review-diff/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [21](#opportunity-21), [58](#opportunity-58)
- **Direct · unknown** · planned · LVL@CMP:prepare-change//trace-approval/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [71](#opportunity-71)
- **Direct · unknown** · planned · LVL@CMP:interpret-ci-run//match-run/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [72](#opportunity-72)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//revision-identity · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-03//review · operation OP@LAB-02//EX-03//CHECK:review//show · check · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74), [96](#opportunity-96) · Order unknown [81](#opportunity-81), [106](#opportunity-106)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//protected-merge · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-03//review · operation OP@LAB-02//EX-03//CHECK:review//show · check · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [69](#opportunity-69), [79](#opportunity-79), [97](#opportunity-97)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//ci-outcome · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-03//review · operation OP@LAB-02//EX-03//CHECK:review//show · check · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [70](#opportunity-70), [98](#opportunity-98)
- **Direct · unknown** · planned · LVL@CMP:prepare-change//review-diff/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-03//review · operation OP@LAB-02//EX-03//CHECK:review//show · check · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [21](#opportunity-21), [58](#opportunity-58), [102](#opportunity-102)
- **Direct · unknown** · planned · LVL@CMP:prepare-change//trace-approval/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-03//review · operation OP@LAB-02//EX-03//CHECK:review//show · check · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [71](#opportunity-71), [103](#opportunity-103)
- **Direct · unknown** · planned · LVL@CMP:interpret-ci-run//match-run/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-03//review · operation OP@LAB-02//EX-03//CHECK:review//show · check · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [72](#opportunity-72), [104](#opportunity-104)
- **Direct · unknown** · planned · TOOL@TOPIC:shell//terminal-and-shell · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · assume · requires · LVL@CMP:run-known-revision//run-command/basic · performance unknown · guidance guided · First introduction W1 · Prior introduction unknown · Preparation unknown · Earlier [25](#opportunity-25)
- **Direct · unknown** · planned · TOOL@TOPIC:browser//browser · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · practises · LVL@CMP:trace-behavior//follow-links/basic · performance unknown · guidance guided · First introduction W2 × 2 · Introduced earlier · Preparation unknown · Earlier [66](#opportunity-66), [73](#opportunity-73) · Order unknown [80](#opportunity-80), [86](#opportunity-86)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//run-command/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · assume · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [33](#opportunity-33)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//revision-identity · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74) · Order unknown [81](#opportunity-81), [96](#opportunity-96)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//follow-links/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [67](#opportunity-67), [75](#opportunity-75) · Order unknown [82](#opportunity-82), [89](#opportunity-89)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//identify-checkout/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [20](#opportunity-20), [37](#opportunity-37) · Later [175](#opportunity-175)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//match-build/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [76](#opportunity-76)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//replay-endpoint/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [77](#opportunity-77)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//report-findings/basic · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [78](#opportunity-78)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//revision-identity · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-04//staging · operation OP@LAB-02//EX-04//CHECK:staging//show · check · performance unknown · guidance guided · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74), [106](#opportunity-106) · Order unknown [81](#opportunity-81), [96](#opportunity-96)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//match-build/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-04//staging · operation OP@LAB-02//EX-04//CHECK:staging//show · check · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [76](#opportunity-76), [109](#opportunity-109)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//replay-endpoint/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-04//staging · operation OP@LAB-02//EX-04//CHECK:staging//show · check · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [77](#opportunity-77), [110](#opportunity-110)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//report-findings/basic · [W2](../plans/plan/PLAN-02/README.md) · assessment · CHECK@LAB-02//EX-04//staging · operation OP@LAB-02//EX-04//CHECK:staging//show · check · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [78](#opportunity-78), [111](#opportunity-111)
- **Direct · unknown** · planned · CMP:communicate-evidence · [W2](../plans/plan/PLAN-02/README.md) · lab · Week 2 boundary · timing week-end · practise · performance explain · guidance guided · Distinguish prediction, observation and interpretation · Example asks for the actual destination and last successful deployment revision. · design/assessment/assessment.md#example-report-entry-for-week-2 · First introduction W10 · Prior introduction unknown · Preparation unknown · Later [169](#opportunity-169), [285](#opportunity-285), [291](#opportunity-291), [293](#opportunity-293), [294](#opportunity-294)
- **Direct · unknown** · planned · TOOL@TOPIC:integration//git · [W2](../plans/plan/PLAN-02/README.md) · software-project · 2026 individual contributions · timing unknown · practise · performance apply · guidance unknown · Push an individual commit · Historical individual requirement. · [individual contributions](../external.md#individual-contributions) · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [6](#opportunity-6) · Order unknown [85](#opportunity-85), [93](#opportunity-93)
- **Direct · unknown** · planned · TOOL@TOPIC:integration//github · [W2](../plans/plan/PLAN-02/README.md) · software-project · 2026 individual contributions · timing unknown · practise · performance apply · guidance unknown · Open an issue-linked PR and approve a peer change · SWP also requires a meaningful comment.
  SET approval metadata cannot establish its quality. · [individual contributions](../external.md#individual-contributions) · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [60](#opportunity-60) · Order unknown [94](#opportunity-94)

## Week 3

[Weekly evidence](../plans/plan/PLAN-03/evidence.md)

### Entry assumptions

- CMP:prepare-change · Prior patch application, without evidence of independent patch design. · design/plans/plan/PLAN-03/plan.ncl · inputs.assumed.background
- CMP:verify-deployment · Previous staging deployment expected.
  No individual diagnostic supplied. · design/plans/plan/PLAN-03/plan.ncl · inputs.assumed.background, requires

### Exercise entry and step assumptions

- **Covered** · CONCEPT@TOPIC:containers/storage//container-writable-layer · W3 #3 · ACT@PLAN-03//predict-storage · OP@PLAN-03//ACT:predict-storage//locate-writes · assume
  - W3 #0 · Lecture · introduce
  - W3 #2 · ACT@PLAN-03//layers · OP@PLAN-03//ACT:layers//trace-writes · introduce
  - W3 #7 · ACT@LAB-03//EX-03//compare · OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practice (guided)
  - W3 #7 · ACT@LAB-03//EX-03//compare · OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practice (guided)
- **Covered** · CONCEPT@TOPIC:containers/storage//named-volume · W3 #3 · ACT@PLAN-03//predict-storage · OP@PLAN-03//ACT:predict-storage//locate-writes · assume
  - W3 #0 · Lecture · introduce
  - W3 #2 · ACT@PLAN-03//layers · OP@PLAN-03//ACT:layers//trace-writes · introduce
  - W3 #7 · ACT@LAB-03//EX-03//compare · OP@LAB-03//EX-03//ACT:compare//compare-mount · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//explain-retained-state · practice (guided)
  - W3 #8 · [CHECK@LAB-03//EX-04//mount-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) · assessment (guided)
  - W4 order unknown · [CHECK@QUIZ-04//q4](../plans/plan/PLAN-04/README.md#overview) · assessment (independent)
- **Covered** · LVL@CMP:recover-service//map-write/basic · W3 #3 · ACT@PLAN-03//predict-storage · OP@PLAN-03//ACT:predict-storage//locate-writes · assume
  - W3 #2 · ACT@PLAN-03//layers · OP@PLAN-03//ACT:layers//trace-writes · introduce
  - W3 #7 · ACT@LAB-03//EX-03//compare · OP@LAB-03//EX-03//ACT:compare//compare-mount · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practice (guided)
  - W3 #7 · [CHECK@LAB-03//EX-03//storage](../plans/plan/PLAN-03/evidence.md#assessment-coverage) · assessment (guided)
  - W3 #8 · [CHECK@LAB-03//EX-04//mount-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) · assessment (guided)
- **Covered** · CONCEPT@TOPIC:containers/storage//named-volume · W3 #4 · ACT@PLAN-03//predict-source · OP@PLAN-03//ACT:predict-source//identify-volume · assume
  - W3 #0 · Lecture · introduce
  - W3 #2 · ACT@PLAN-03//layers · OP@PLAN-03//ACT:layers//trace-writes · introduce
  - W3 #7 · ACT@LAB-03//EX-03//compare · OP@LAB-03//EX-03//ACT:compare//compare-mount · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//explain-retained-state · practice (guided)
  - W3 #8 · [CHECK@LAB-03//EX-04//mount-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) · assessment (guided)
  - W4 order unknown · [CHECK@QUIZ-04//q4](../plans/plan/PLAN-04/README.md#overview) · assessment (independent)
- **Covered** · CONCEPT@TOPIC:containers/storage//named-volume · W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//identify-source · assume
  - W3 #0 · Lecture · introduce
  - W3 #2 · ACT@PLAN-03//layers · OP@PLAN-03//ACT:layers//trace-writes · introduce
  - W3 #7 · ACT@LAB-03//EX-03//compare · OP@LAB-03//EX-03//ACT:compare//compare-mount · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practice (guided)
  - W3 #8 · ACT@LAB-03//EX-04//repair · OP@LAB-03//EX-04//ACT:repair//explain-retained-state · practice (guided)
  - W3 #8 · [CHECK@LAB-03//EX-04//mount-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) · assessment (guided)
  - W4 order unknown · [CHECK@QUIZ-04//q4](../plans/plan/PLAN-04/README.md#overview) · assessment (independent)

### Demand paths

- **Direct · unknown** · planned · LVL@CMP:prepare-change//review-diff/basic · [W3](../plans/plan/PLAN-03/README.md) · quiz · CHECK@QUIZ-03//q1 · operation OP@QUIZ-03//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [21](#opportunity-21), [58](#opportunity-58), [102](#opportunity-102)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//revision-identity · [W3](../plans/plan/PLAN-03/README.md) · quiz · CHECK@QUIZ-03//q2 · operation OP@QUIZ-03//CHECK:q2//select · timing quiz-start · check · performance recognize · guidance independent · knowledge recognize · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74), [81](#opportunity-81), [96](#opportunity-96), [106](#opportunity-106)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//compare-release/basic · [W3](../plans/plan/PLAN-03/README.md) · quiz · CHECK@QUIZ-03//q3 · operation OP@QUIZ-03//CHECK:q3//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [83](#opportunity-83) · Later [176](#opportunity-176), [191](#opportunity-191)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//identify-checkout/basic · [W3](../plans/plan/PLAN-03/README.md) · quiz · CHECK@QUIZ-03//q5 · operation OP@QUIZ-03//CHECK:q5//select · timing quiz-start · check · performance recognize · guidance independent · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [20](#opportunity-20), [37](#opportunity-37), [108](#opportunity-108) · Later [175](#opportunity-175)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lecture · PLAN-03/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · wiki/containers/storage.md#restart-preserves-writable-layer · First introduction W3 × 2 · Prior introduction unknown · Preparation unknown · Later [135](#opportunity-135), [140](#opportunity-140) · Order unknown [115](#opportunity-115), [121](#opportunity-121)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · lecture · PLAN-03/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:containers/storage//container-mount · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · First introduction W3 × 2 · Prior introduction unknown · Preparation unknown · Later [146](#opportunity-146) · Order unknown [116](#opportunity-116), [122](#opportunity-122)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//container-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//locate-writes · assume · performance unknown · guidance unknown · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · knowledge apply · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [121](#opportunity-121) · Later [135](#opportunity-135), [140](#opportunity-140) · Order unknown [115](#opportunity-115)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//named-volume · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//locate-writes · assume · performance unknown · guidance unknown · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · knowledge apply · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [123](#opportunity-123) · Later [147](#opportunity-147), [152](#opportunity-152), [168](#opportunity-168) · Order unknown [117](#opportunity-117)
- **Direct · unknown** · planned · LVL@CMP:recover-service//map-write/basic · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//locate-writes · assume · performance unknown · guidance unknown · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [124](#opportunity-124) · Later [148](#opportunity-148), [153](#opportunity-153), [158](#opportunity-158), [164](#opportunity-164)
- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · practise · performance unknown · guidance guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · knowledge explain, apply · First introduction W3 · Prior introduction unknown · Preparation unknown · Later [136](#opportunity-136), [137](#opportunity-137) · Order unknown [118](#opportunity-118)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · practise · performance unknown · guidance guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · knowledge explain, apply · → CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · wiki/containers/storage.md#restart-preserves-writable-layer · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [121](#opportunity-121) · Later [135](#opportunity-135), [140](#opportunity-140) · Order unknown [115](#opportunity-115)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//named-volume · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-source · activity predict-source · operation OP@PLAN-03//ACT:predict-source//identify-volume · assume · performance unknown · guidance unknown · Ask what evidence would distinguish a disconnected volume from deletion. · knowledge recognize · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [123](#opportunity-123) · Later [147](#opportunity-147), [152](#opportunity-152), [168](#opportunity-168) · Order unknown [117](#opportunity-117)
- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-source · activity predict-source · operation OP@PLAN-03//ACT:predict-source//compare-lookups · practise · performance unknown · guidance guided · Ask what evidence would distinguish a disconnected volume from deletion. · knowledge apply · changed case · First introduction W3 · Prior introduction unknown · Preparation unknown · Later [157](#opportunity-157), [163](#opportunity-163) · Order unknown [119](#opportunity-119)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-source · activity predict-source · operation OP@PLAN-03//ACT:predict-source//compare-lookups · practise · performance unknown · guidance guided · Ask what evidence would distinguish a disconnected volume from deletion. · knowledge apply · changed case · → CONCEPT@TOPIC:containers/storage//container-mount · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [122](#opportunity-122) · Later [146](#opportunity-146) · Order unknown [116](#opportunity-116)
- **Direct · unknown** · planned · LVL@CMP:recover-service//capture-baseline/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [128](#opportunity-128)
- **Direct · unknown** · planned · LVL@CMP:recover-service//capture-baseline/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-01//baseline · operation OP@LAB-03//EX-01//CHECK:baseline//show · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [127](#opportunity-127) · Order unknown [128](#opportunity-128)
- **Direct · unknown** · planned · LVL@CMP:recover-service//capture-baseline/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//record-baseline · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [127](#opportunity-127)
- **Direct · unknown** · planned · TOOL@TOPIC:containers/storage//docker-compose · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · practise · practises · LVL@CMP:recover-service//change-container/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [143](#opportunity-143)
- **Direct · unknown** · planned · LVL@CMP:recover-service//change-container/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [144](#opportunity-144)
- **Direct · unknown** · planned · LVL@CMP:recover-service//isolate-restart/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:recover-service//retry-save/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:recover-service//compare-instances/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [120](#opportunity-120) · Order unknown [138](#opportunity-138), [141](#opportunity-141), [154](#opportunity-154), [159](#opportunity-159), [165](#opportunity-165)
- **Direct · unknown** · planned · LVL@CMP:recover-service//verify-recovery/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:recover-service//retry-save/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-02//recovery-demo · operation OP@LAB-03//EX-02//CHECK:recovery-demo//retry · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [132](#opportunity-132)
- **Direct · unknown** · planned · LVL@CMP:recover-service//compare-instances/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-02//recovery-demo · operation OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services · check · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [120](#opportunity-120), [133](#opportunity-133) · Order unknown [138](#opportunity-138), [141](#opportunity-141), [154](#opportunity-154), [159](#opportunity-159), [165](#opportunity-165)
- **Direct · unknown** · planned · LVL@CMP:recover-service//verify-recovery/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-02//recovery-demo · operation OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [134](#opportunity-134)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//container-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practise · performance unknown · guidance guided · knowledge apply · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [115](#opportunity-115), [121](#opportunity-121) · Later [140](#opportunity-140)
- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practise · performance unknown · guidance guided · knowledge apply · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [118](#opportunity-118), [125](#opportunity-125) · Later [137](#opportunity-137)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · wiki/containers/storage.md#restart-preserves-writable-layer · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [115](#opportunity-115), [121](#opportunity-121) · Later [140](#opportunity-140)
- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · performance unknown · guidance guided · knowledge apply · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [118](#opportunity-118), [125](#opportunity-125), [136](#opportunity-136)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · wiki/containers/storage.md#restart-preserves-writable-layer · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [115](#opportunity-115), [121](#opportunity-121), [135](#opportunity-135) · Later [140](#opportunity-140)
- **Direct · unknown** · planned · LVL@CMP:recover-service//compare-instances/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [120](#opportunity-120) · Later [141](#opportunity-141) · Order unknown [133](#opportunity-133), [154](#opportunity-154), [159](#opportunity-159), [165](#opportunity-165)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//compare-rows/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · performance unknown · guidance guided · First introduction W7 · Prior introduction unknown · Preparation unknown · Later [142](#opportunity-142), [228](#opportunity-228), [253](#opportunity-253) · Order unknown [161](#opportunity-161), [167](#opportunity-167)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//container-writable-layer · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · performance unknown · guidance guided · knowledge apply · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [115](#opportunity-115), [121](#opportunity-121), [135](#opportunity-135)
- **Direct · unknown** · planned · LVL@CMP:recover-service//compare-instances/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [120](#opportunity-120), [138](#opportunity-138) · Order unknown [133](#opportunity-133), [154](#opportunity-154), [159](#opportunity-159), [165](#opportunity-165)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//compare-rows/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · performance unknown · guidance guided · First introduction W7 · Prior introduction unknown · Preparation unknown · Earlier [139](#opportunity-139) · Later [228](#opportunity-228), [253](#opportunity-253) · Order unknown [161](#opportunity-161), [167](#opportunity-167)
- **Direct · unknown** · planned · TOOL@TOPIC:containers/storage//docker-compose · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · practise · practises · LVL@CMP:recover-service//change-container/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [129](#opportunity-129)
- **Direct · unknown** · planned · LVL@CMP:recover-service//change-container/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [130](#opportunity-130)
- **Direct · unknown** · planned · TOOL@TOPIC:containers/storage//docker · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · practises · LVL@CMP:recover-service//inspect-mount/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [151](#opportunity-151), [156](#opportunity-156), [162](#opportunity-162)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//container-mount · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided · knowledge apply · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [116](#opportunity-116), [122](#opportunity-122)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//named-volume · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided · knowledge apply · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [117](#opportunity-117), [123](#opportunity-123) · Order unknown [152](#opportunity-152), [168](#opportunity-168)
- **Direct · unknown** · planned · LVL@CMP:recover-service//map-write/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [124](#opportunity-124) · Order unknown [153](#opportunity-153), [158](#opportunity-158), [164](#opportunity-164)
- **Direct · unknown** · planned · LVL@CMP:recover-service//inspect-mount/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [155](#opportunity-155), [160](#opportunity-160), [166](#opportunity-166)
- **Direct · unknown** · planned · LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [240](#opportunity-240), [265](#opportunity-265)
- **Direct · unknown** · planned · LVL@CMP:recover-service//map-write/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-03//storage · operation OP@LAB-03//EX-03//CHECK:storage//show · check · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [124](#opportunity-124), [148](#opportunity-148) · Order unknown [153](#opportunity-153), [158](#opportunity-158), [164](#opportunity-164)
- **Direct · unknown** · planned · LVL@CMP:recover-service//compare-instances/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-03//storage · operation OP@LAB-03//EX-03//CHECK:storage//show · check · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [120](#opportunity-120), [138](#opportunity-138), [141](#opportunity-141) · Order unknown [133](#opportunity-133), [154](#opportunity-154), [159](#opportunity-159), [165](#opportunity-165)
- **Direct · unknown** · planned · LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-03//storage · operation OP@LAB-03//EX-03//CHECK:storage//show · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [150](#opportunity-150) · Later [240](#opportunity-240), [265](#opportunity-265)
- **Direct · unknown** · planned · TOOL@TOPIC:containers/storage//docker · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · practises · LVL@CMP:recover-service//inspect-mount/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [156](#opportunity-156), [162](#opportunity-162) · Order unknown [145](#opportunity-145)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//named-volume · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · performance unknown · guidance guided · knowledge recognize · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [117](#opportunity-117), [123](#opportunity-123) · Later [168](#opportunity-168) · Order unknown [147](#opportunity-147)
- **Direct · unknown** · planned · LVL@CMP:recover-service//map-write/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [124](#opportunity-124) · Later [158](#opportunity-158), [164](#opportunity-164) · Order unknown [148](#opportunity-148)
- **Direct · unknown** · planned · LVL@CMP:recover-service//compare-instances/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [120](#opportunity-120) · Later [159](#opportunity-159), [165](#opportunity-165) · Order unknown [133](#opportunity-133), [138](#opportunity-138), [141](#opportunity-141)
- **Direct · unknown** · planned · LVL@CMP:recover-service//inspect-mount/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [160](#opportunity-160), [166](#opportunity-166) · Order unknown [149](#opportunity-149)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//named-volume · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//identify-source · assume · performance unknown · guidance unknown · knowledge recognize · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [117](#opportunity-117), [123](#opportunity-123), [152](#opportunity-152) · Later [168](#opportunity-168) · Order unknown [147](#opportunity-147)
- **Direct · unknown** · planned · TOOL@TOPIC:containers/storage//docker · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · practises · LVL@CMP:recover-service//inspect-mount/basic · performance unknown · guidance guided · changed case · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [151](#opportunity-151) · Later [162](#opportunity-162) · Order unknown [145](#opportunity-145)
- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · knowledge apply · changed case · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [119](#opportunity-119), [126](#opportunity-126) · Later [163](#opportunity-163)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · knowledge apply · changed case · → CONCEPT@TOPIC:containers/storage//container-mount · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [116](#opportunity-116), [122](#opportunity-122) · Order unknown [146](#opportunity-146)
- **Direct · unknown** · planned · LVL@CMP:recover-service//map-write/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · changed case · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [124](#opportunity-124), [153](#opportunity-153) · Later [164](#opportunity-164) · Order unknown [148](#opportunity-148)
- **Direct · unknown** · planned · LVL@CMP:recover-service//compare-instances/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · changed case · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [120](#opportunity-120), [154](#opportunity-154) · Later [165](#opportunity-165) · Order unknown [133](#opportunity-133), [138](#opportunity-138), [141](#opportunity-141)
- **Direct · unknown** · planned · LVL@CMP:recover-service//inspect-mount/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · changed case · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [155](#opportunity-155) · Later [166](#opportunity-166) · Order unknown [149](#opportunity-149)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//compare-rows/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · changed case · First introduction W7 · Prior introduction unknown · Preparation unknown · Later [167](#opportunity-167), [228](#opportunity-228), [253](#opportunity-253) · Order unknown [139](#opportunity-139), [142](#opportunity-142)
- **Direct · unknown** · planned · TOOL@TOPIC:containers/storage//docker · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · practises · LVL@CMP:recover-service//inspect-mount/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [151](#opportunity-151), [156](#opportunity-156) · Order unknown [145](#opportunity-145)
- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided · knowledge apply · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [119](#opportunity-119), [126](#opportunity-126), [157](#opportunity-157)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:containers/storage//container-mount · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [116](#opportunity-116), [122](#opportunity-122) · Order unknown [146](#opportunity-146)
- **Direct · unknown** · planned · LVL@CMP:recover-service//map-write/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [124](#opportunity-124), [153](#opportunity-153), [158](#opportunity-158) · Order unknown [148](#opportunity-148)
- **Direct · unknown** · planned · LVL@CMP:recover-service//compare-instances/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [120](#opportunity-120), [154](#opportunity-154), [159](#opportunity-159) · Order unknown [133](#opportunity-133), [138](#opportunity-138), [141](#opportunity-141)
- **Direct · unknown** · planned · LVL@CMP:recover-service//inspect-mount/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [155](#opportunity-155), [160](#opportunity-160) · Order unknown [149](#opportunity-149)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//compare-rows/basic · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided · First introduction W7 · Prior introduction unknown · Preparation unknown · Earlier [161](#opportunity-161) · Later [228](#opportunity-228), [253](#opportunity-253) · Order unknown [139](#opportunity-139), [142](#opportunity-142)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//named-volume · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//explain-retained-state · practise · performance unknown · guidance guided · knowledge explain · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [117](#opportunity-117), [123](#opportunity-123), [152](#opportunity-152) · Order unknown [147](#opportunity-147)
- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-04//mount-demo · check · performance unknown · guidance guided · OP@LAB-03//EX-04//CHECK:mount-demo//predict · apply · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · explain · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [119](#opportunity-119), [126](#opportunity-126), [157](#opportunity-157), [163](#opportunity-163)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-04//mount-demo · check · performance unknown · guidance guided · OP@LAB-03//EX-04//CHECK:mount-demo//predict · apply · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · explain · → CONCEPT@TOPIC:containers/storage//container-mount · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [116](#opportunity-116), [122](#opportunity-122) · Order unknown [146](#opportunity-146)
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//named-volume · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-04//mount-demo · operation OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · check · performance unknown · guidance guided · knowledge explain · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [117](#opportunity-117), [123](#opportunity-123), [152](#opportunity-152), [168](#opportunity-168) · Order unknown [147](#opportunity-147)
- **Direct · unknown** · planned · LVL@CMP:recover-service//map-write/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-04//mount-demo · operation OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · check · performance unknown · guidance guided · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [124](#opportunity-124), [153](#opportunity-153), [158](#opportunity-158), [164](#opportunity-164) · Order unknown [148](#opportunity-148)
- **Direct · unknown** · planned · LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · [W3](../plans/plan/PLAN-03/README.md) · assessment · CHECK@LAB-03//EX-04//mount-demo · operation OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [240](#opportunity-240), [265](#opportunity-265) · Order unknown [150](#opportunity-150)
- **Direct · unknown** · planned · CMP:communicate-evidence · [W3](../plans/plan/PLAN-03/README.md) · software-project · Development process · timing unknown · practise · performance explain · guidance unknown · Document reproducible development setup · Containers are one option.
  The lab can supply evidence about required mounts. · [development setup](../external.md#development-setup) · First introduction W10 · Prior introduction unknown · Preparation unknown · Earlier [112](#opportunity-112) · Later [285](#opportunity-285), [291](#opportunity-291), [293](#opportunity-293), [294](#opportunity-294)

## Week 4

[Weekly evidence](../plans/plan/PLAN-04/evidence.md)

### Entry assumptions

- CMP:verify-deployment · Prior staging use and patch application expected.
  No individual verification supplied. · design/plans/plan/PLAN-04/plan.ncl · inputs.assumed.background
- TOOL@TOPIC:containers/storage//docker-compose · Inspect a running container before interpreting its publication. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · Assume

### Exercise entry and step assumptions

- **Late in mapped activities (earlier coverage unknown)** · CONCEPT@TOPIC:networking//loopback-address · W4 #2 · ACT@LAB-04//EX-02//probe · OP@LAB-04//EX-02//ACT:probe//locate-loopback · assume
  - W4 #0 · Lecture · introduce
  - W4 #2 · ACT@LAB-04//EX-02//probe · OP@LAB-04//EX-02//ACT:probe//explain-destinations · practice (guided)
  - W4 #3 · [CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) · assessment (guided)
- **Covered** · CONCEPT@TOPIC:networking//loopback-address · W4 #2 · EX@LAB-04//EX-02 · entry
  - W4 #0 · Lecture · introduce
  - W4 #2 · ACT@LAB-04//EX-02//probe · OP@LAB-04//EX-02//ACT:probe//explain-destinations · practice (guided)
  - W4 #3 · [CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) · assessment (guided)
- **Unknown** · CONCEPT@TOPIC:networking//published-port · W4 #3 · ACT@LAB-04//EX-03//retest · OP@LAB-04//EX-03//ACT:retest//read-port · assume
  - W4 #0 · Lecture · introduce
  - W4 #2 · ACT@LAB-04//EX-02//probe · OP@LAB-04//EX-02//ACT:probe//explain-destinations · practice (guided)
  - W4 #3 · [CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) · assessment (guided)
  - W5 order unknown · [CHECK@QUIZ-05//q1](../plans/plan/PLAN-05/README.md#overview) · assessment (independent)
  - W6 order unknown · [CHECK@QUIZ-06//q5](../plans/plan/PLAN-06/README.md#overview) · assessment (independent)
- **Covered** · LVL@CMP:verify-deployment//compare-release/basic · W4 #3 · ACT@LAB-04//EX-03//retest · OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · assume
  - W2 #6 · ACT@LAB-02//EX-01//baseline · OP@LAB-02//EX-01//ACT:baseline//baseline · practice (guided)
  - W2 #6 · [CHECK@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/evidence.md#assessment-coverage) · assessment (guided)
  - W3 order unknown · [CHECK@QUIZ-03//q3](../plans/plan/PLAN-03/README.md#overview) · assessment (independent)
  - W4 #1 · ACT@LAB-04//EX-01//verify-build · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · practice (guided)
  - W4 #3 · ACT@LAB-04//EX-03//retest · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · practice (guided)
  - W4 #1 · [CHECK@LAB-04//EX-01//build-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) · assessment (guided)
  - W5 order unknown · [CHECK@QUIZ-05//q3](../plans/plan/PLAN-05/README.md#overview) · assessment (independent)
- **Covered** · CONCEPT@TOPIC:networking//published-port · W4 #3 · EX@LAB-04//EX-03 · entry
  - W4 #0 · Lecture · introduce
  - W4 #2 · ACT@LAB-04//EX-02//probe · OP@LAB-04//EX-02//ACT:probe//explain-destinations · practice (guided)
  - W4 #3 · [CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) · assessment (guided)
  - W5 order unknown · [CHECK@QUIZ-05//q1](../plans/plan/PLAN-05/README.md#overview) · assessment (independent)
  - W6 order unknown · [CHECK@QUIZ-06//q5](../plans/plan/PLAN-06/README.md#overview) · assessment (independent)

### Demand paths

- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W4](../plans/plan/PLAN-04/README.md) · quiz · CHECK@QUIZ-04//q1 · operation OP@QUIZ-04//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [119](#opportunity-119), [126](#opportunity-126), [157](#opportunity-157), [163](#opportunity-163)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W4](../plans/plan/PLAN-04/README.md) · quiz · CHECK@QUIZ-04//q1 · operation OP@QUIZ-04//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · → CONCEPT@TOPIC:containers/storage//container-mount · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [116](#opportunity-116), [122](#opportunity-122), [146](#opportunity-146)
- **Direct · unknown** · planned · LVL@CMP:recover-service//map-write/intermediate · [W4](../plans/plan/PLAN-04/README.md) · quiz · CHECK@QUIZ-04//q3 · operation OP@QUIZ-04//CHECK:q3//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CONCEPT@TOPIC:containers/storage//named-volume · [W4](../plans/plan/PLAN-04/README.md) · quiz · CHECK@QUIZ-04//q4 · operation OP@QUIZ-04//CHECK:q4//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [117](#opportunity-117), [123](#opportunity-123), [147](#opportunity-147), [152](#opportunity-152), [168](#opportunity-168)
- **Direct · unknown** · planned · LVL@CMP:prepare-change//review-diff/basic · [W4](../plans/plan/PLAN-04/README.md) · quiz · CHECK@QUIZ-04//q5 · operation OP@QUIZ-04//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [21](#opportunity-21), [58](#opportunity-58), [102](#opportunity-102)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lecture · PLAN-04/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · First introduction W4 · Prior introduction unknown · Preparation unknown · Later [188](#opportunity-188) · Order unknown [170](#opportunity-170)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lecture · PLAN-04/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · First introduction W4 · Prior introduction unknown · Preparation unknown · Later [189](#opportunity-189) · Order unknown [171](#opportunity-171)
- **Direct · unknown** · planned · TOOL@TOPIC:ssh//ssh · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · practise · practises · LVL@CMP:run-known-revision//connect-host/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//connect-host/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//identify-checkout/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [20](#opportunity-20), [37](#opportunity-37), [108](#opportunity-108)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//compare-release/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [83](#opportunity-83) · Order unknown [191](#opportunity-191)
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//identify-checkout/basic · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-01//build-demo · operation OP@LAB-04//EX-01//CHECK:build-demo//identify-host · check · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [20](#opportunity-20), [37](#opportunity-37), [108](#opportunity-108), [175](#opportunity-175)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//compare-release/basic · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-01//build-demo · operation OP@LAB-04//EX-01//CHECK:build-demo//probe-build · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [83](#opportunity-83), [176](#opportunity-176) · Order unknown [191](#opportunity-191)
- **Direct · unknown** · planned · TOOL@TOPIC:networking//curl · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//request-loopback · practise · practises · LVL@CMP:localize-reachability-failure//probe-curl/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [182](#opportunity-182)
- **Direct · unknown** · planned · LVL@CMP:localize-reachability-failure//probe-curl/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//request-loopback · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [185](#opportunity-185)
- **Direct · unknown** · planned · TOOL@TOPIC:observability//openobserve · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · practises · LVL@CMP:trace-behavior//read-view/basic · performance unknown · guidance guided · First introduction W9 · Prior introduction unknown · Preparation unknown · Later [183](#opportunity-183) · Order unknown [194](#opportunity-194)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//read-view/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [186](#opportunity-186) · Order unknown [195](#opportunity-195)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//correlate-response/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [196](#opportunity-196)
- **Direct · unknown** · planned · TOOL@TOPIC:networking//curl · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · practises · LVL@CMP:localize-reachability-failure//probe-curl/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [177](#opportunity-177)
- **Direct · unknown** · planned · TOOL@TOPIC:observability//openobserve · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · practises · LVL@CMP:trace-behavior//read-view/basic · performance unknown · guidance guided · First introduction W9 · Prior introduction unknown · Preparation unknown · Earlier [179](#opportunity-179) · Order unknown [194](#opportunity-194)
- **Direct · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided · knowledge apply · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [172](#opportunity-172) · Later [190](#opportunity-190) · Order unknown [192](#opportunity-192)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [170](#opportunity-170) · Later [188](#opportunity-188)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171) · Later [189](#opportunity-189)
- **Direct · unknown** · planned · LVL@CMP:localize-reachability-failure//probe-curl/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [178](#opportunity-178)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//read-view/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [180](#opportunity-180) · Order unknown [195](#opportunity-195)
- **Direct · unknown** · planned · LVL@CMP:localize-reachability-failure//compare-probes/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CONCEPT@TOPIC:networking//loopback-address · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//locate-loopback · assume · performance unknown · guidance unknown · knowledge apply · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [170](#opportunity-170) · Later [188](#opportunity-188)
- **Direct · unknown** · planned · CONCEPT@TOPIC:networking//loopback-address · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · performance unknown · guidance guided · knowledge explain · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [170](#opportunity-170)
- **Direct · unknown** · planned · CONCEPT@TOPIC:networking//published-port · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · performance unknown · guidance guided · knowledge explain · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171)
- **Direct · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · performance unknown · guidance guided · knowledge explain · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [172](#opportunity-172), [184](#opportunity-184) · Order unknown [192](#opportunity-192)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · performance unknown · guidance guided · knowledge explain · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [170](#opportunity-170)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · performance unknown · guidance guided · knowledge explain · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//compare-release/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [83](#opportunity-83) · Order unknown [176](#opportunity-176)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//compare-release/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · assume · performance unknown · guidance unknown · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [83](#opportunity-83), [191](#opportunity-191) · Order unknown [176](#opportunity-176)
- **Direct · unknown** · planned · CONCEPT@TOPIC:networking//published-port · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//read-port · assume · performance unknown · guidance unknown · knowledge recognize · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171) · Order unknown [189](#opportunity-189)
- **Direct · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · performance unknown · guidance guided · knowledge apply · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [172](#opportunity-172) · Order unknown [184](#opportunity-184), [190](#opportunity-190)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [170](#opportunity-170) · Order unknown [188](#opportunity-188)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · performance unknown · guidance guided · knowledge apply · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171) · Order unknown [189](#opportunity-189)
- **Direct · unknown** · planned · LVL@CMP:localize-reachability-failure//verify-route/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:observability//openobserve · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · practise · practises · LVL@CMP:trace-behavior//read-view/basic · performance unknown · guidance guided · First introduction W9 · Prior introduction unknown · Preparation unknown · Order unknown [179](#opportunity-179), [183](#opportunity-183)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//read-view/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [180](#opportunity-180), [186](#opportunity-186)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//correlate-response/basic · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [181](#opportunity-181)
- **Direct · unknown** · planned · CONCEPT@TOPIC:networking//loopback-address · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-03//route-demo · operation OP@LAB-04//EX-03//CHECK:route-demo//explain-results · check · performance unknown · guidance guided · knowledge recognize · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [170](#opportunity-170) · Order unknown [188](#opportunity-188)
- **Direct · unknown** · planned · CONCEPT@TOPIC:networking//published-port · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-03//route-demo · operation OP@LAB-04//EX-03//CHECK:route-demo//explain-results · check · performance unknown · guidance guided · knowledge explain · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171) · Order unknown [189](#opportunity-189)
- **Direct · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-03//route-demo · check · performance unknown · guidance guided · OP@LAB-04//EX-03//CHECK:route-demo//explain-results · explain · OP@LAB-04//EX-03//CHECK:route-demo//diagnose · apply · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [172](#opportunity-172), [192](#opportunity-192) · Order unknown [184](#opportunity-184), [190](#opportunity-190)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-03//route-demo · check · performance unknown · guidance guided · OP@LAB-04//EX-03//CHECK:route-demo//explain-results · explain · OP@LAB-04//EX-03//CHECK:route-demo//diagnose · apply · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [170](#opportunity-170) · Order unknown [188](#opportunity-188)
- **Indirect · unknown** · planned · PRIN@TOPIC:networking//loopback-only-publication · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-03//route-demo · check · performance unknown · guidance guided · OP@LAB-04//EX-03//CHECK:route-demo//explain-results · explain · OP@LAB-04//EX-03//CHECK:route-demo//diagnose · apply · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171) · Order unknown [189](#opportunity-189)
- **Direct · unknown** · planned · LVL@CMP:localize-reachability-failure//verify-route/basic · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-03//route-demo · operation OP@LAB-04//EX-03//CHECK:route-demo//verify-route · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [193](#opportunity-193)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//correlate-response/basic · [W4](../plans/plan/PLAN-04/README.md) · assessment · CHECK@LAB-04//EX-03//route-demo · operation OP@LAB-04//EX-03//CHECK:route-demo//match-event · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [196](#opportunity-196) · Order unknown [181](#opportunity-181)
- **Direct · unknown** · planned · CMP:verify-deployment · [W4](../plans/plan/PLAN-04/README.md) · software-project · Sprint release · timing unknown · practise · performance apply · guidance unknown · Make the released increment accessible to the customer and TA · Agreed access method allowed.
  One laptop check cannot establish continued availability. · [sprint release](../external.md#sprint-release) · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [62](#opportunity-62) · Later [204](#opportunity-204)
- **Indirect · unknown** · planned · CMP:verify-deployment · [W4](../plans/plan/PLAN-04/README.md) · software-project · Sprint release · timing unknown · practise · performance apply · guidance unknown · Make the released increment accessible to the customer and TA · Agreed access method allowed.
  One laptop check cannot establish continued availability. · [sprint release](../external.md#sprint-release) · → CONCEPT@TOPIC:integration//revision-identity · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74), [81](#opportunity-81), [96](#opportunity-96), [106](#opportunity-106)

## Week 5

[Weekly evidence](../plans/plan/PLAN-05/evidence.md)

### Entry assumptions

- CMP:trace-behavior · Staging precedes this investigation.
  Prior request tracing does not establish session or ownership knowledge. · design/plans/plan/PLAN-05/plan.ncl · requires, outcomes.expected.scope

### Demand paths

- **Direct · unknown** · planned · CONCEPT@TOPIC:networking//published-port · [W5](../plans/plan/PLAN-05/README.md) · quiz · CHECK@QUIZ-05//q1 · operation OP@QUIZ-05//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171), [189](#opportunity-189)
- **Direct · unknown** · planned · LVL@CMP:verify-deployment//compare-release/basic · [W5](../plans/plan/PLAN-05/README.md) · quiz · CHECK@QUIZ-05//q3 · operation OP@QUIZ-05//CHECK:q3//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [83](#opportunity-83), [176](#opportunity-176), [191](#opportunity-191)
- **Direct · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W5](../plans/plan/PLAN-05/README.md) · quiz · CHECK@QUIZ-05//q5 · operation OP@QUIZ-05//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W3 · Introduced earlier · Preparation unknown · Earlier [119](#opportunity-119), [126](#opportunity-126), [157](#opportunity-157), [163](#opportunity-163)
- **Indirect · unknown** · planned · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · [W5](../plans/plan/PLAN-05/README.md) · quiz · CHECK@QUIZ-05//q5 · operation OP@QUIZ-05//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · → CONCEPT@TOPIC:containers/storage//container-mount · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · First introduction W3 × 2 · Introduced earlier · Preparation unknown · Earlier [116](#opportunity-116), [122](#opportunity-122), [146](#opportunity-146)
- **Indirect · unknown** · planned · CMP:verify-access-rule · [W5](../plans/plan/PLAN-05/README.md) · lecture · PLAN-05/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · design/competencies/cmp/verify-access-rule.md#L12-L18 · First introduction W5 · Prior introduction unknown · Preparation unknown · Order unknown [198](#opportunity-198)
- **Indirect · unknown** · planned · CMP:locate-code · [W5](../plans/plan/PLAN-05/README.md) · lecture · PLAN-05/lecture · introduce · performance unknown · guidance unknown · form unspecified · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · unresolved endpoint · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · Match response ID to application event · [W5](../plans/plan/PLAN-05/README.md) · lab · Week 5 boundary · timing week-end · practise · performance apply · guidance guided · Match the response to its event · Planned browser and documented API comparison with the same identity. · design/curriculum/scenarios.md#L20 · unresolved endpoint · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CMP:verify-deployment · [W5](../plans/plan/PLAN-05/README.md) · software-project · 2026 customer access · timing unknown · practise · performance apply · guidance unknown · Provide customer and TA access to the increment · No owner-only poll rule specified. · [customer access](../external.md#customer-access) · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [62](#opportunity-62), [197](#opportunity-197)
- **Indirect · unknown** · planned · CMP:verify-deployment · [W5](../plans/plan/PLAN-05/README.md) · software-project · 2026 customer access · timing unknown · practise · performance apply · guidance unknown · Provide customer and TA access to the increment · No owner-only poll rule specified. · [customer access](../external.md#customer-access) · → CONCEPT@TOPIC:integration//revision-identity · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [65](#opportunity-65), [74](#opportunity-74), [81](#opportunity-81), [96](#opportunity-96), [106](#opportunity-106)
- **Direct · unknown** · planned · CMP:prevent-credential-disclosure · [W5](../plans/plan/PLAN-05/README.md) · software-project · 2026 customer access · timing unknown · assume · performance apply · guidance unknown · Separate private access details from public evidence · Private submission channel specified. · [private evidence](../external.md#private-evidence) · First introduction — · Prior introduction unknown · Preparation unknown

## Week 6

[Weekly evidence](../plans/plan/PLAN-06/evidence.md)

### Entry assumptions

- TOOL@TOPIC:backend//python-debugger · Earlier caller inspection is requested.
  No diagnostic establishes unaided debugger setup or breakpoint choice. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise

### Demand paths

- **Direct · unknown** · planned · CONCEPT@TOPIC:access//authorization · [W6](../plans/plan/PLAN-06/README.md) · quiz · CHECK@QUIZ-06//q1 · operation OP@QUIZ-06//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W5 · Introduced earlier · Preparation unknown · Earlier [198](#opportunity-198)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//match-events/basic · [W6](../plans/plan/PLAN-06/README.md) · quiz · CHECK@QUIZ-06//q2 · operation OP@QUIZ-06//CHECK:q2//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Later [254](#opportunity-254)
- **Direct · unknown** · planned · CONCEPT@TOPIC:access//authorization · [W6](../plans/plan/PLAN-06/README.md) · quiz · CHECK@QUIZ-06//q3 · operation OP@QUIZ-06//CHECK:q3//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W5 · Introduced earlier · Preparation unknown · Earlier [198](#opportunity-198)
- **Direct · unknown** · planned · CONCEPT@TOPIC:access//authorization · [W6](../plans/plan/PLAN-06/README.md) · quiz · CHECK@QUIZ-06//q4 · operation OP@QUIZ-06//CHECK:q4//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W5 · Introduced earlier · Preparation unknown · Earlier [198](#opportunity-198)
- **Direct · unknown** · planned · CONCEPT@TOPIC:networking//published-port · [W6](../plans/plan/PLAN-06/README.md) · quiz · CHECK@QUIZ-06//q5 · operation OP@QUIZ-06//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W4 · Introduced earlier · Preparation unknown · Earlier [171](#opportunity-171), [189](#opportunity-189)
- **Indirect · unknown** · planned · CMP:locate-code · [W6](../plans/plan/PLAN-06/README.md) · lecture · PLAN-06/lecture · introduce · performance unknown · guidance unknown · form unspecified · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · unresolved endpoint · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CMP:trace-behavior · [W6](../plans/plan/PLAN-06/README.md) · software-project · 2026 assignments · timing unknown · practise · performance explain · guidance unknown · Explain a multi-component request and its boundaries · SWP requires a sequence diagram.
  Week 6 traces supplied code only. · [sequence diagrams](../external.md#sequence-diagrams) · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [63](#opportunity-63), [200](#opportunity-200) · Later [283](#opportunity-283) · Order unknown [207](#opportunity-207)
- **Direct · unknown** · planned · CMP:judge-compliance · [W6](../plans/plan/PLAN-06/README.md) · software-project · 2026 assignments · timing unknown · practise · performance apply · guidance unknown · Verify maintenance acceptance criteria before merge · Keep affected tests current.
  Running supplied checks samples only part of this work. · [maintenance](../external.md#maintenance) · First introduction W10 · Prior introduction unknown · Preparation unknown · Later [273](#opportunity-273), [280](#opportunity-280), [289](#opportunity-289)

## Week 7

[Weekly evidence](../plans/plan/PLAN-07/evidence.md)

### Entry assumptions

- CMP:trace-behavior · Prior request correlation and persistence practice expected. · design/plans/plan/PLAN-07/plan.ncl · inputs.assumed.background
- CMP:locate-code · First attempt before hints.
  Week 6 asks for handler location without verifying unaided route matching. · design/curriculum/week-7.md#L18-L36

### Exercise entry and step assumptions

- **Covered** · CONCEPT@TOPIC:database//composite-key · W7 #4 · ACT@PLAN-07//lookup · OP@PLAN-07//ACT:lookup//filter-choices · assume
  - W7 #1 · ACT@PLAN-07//keys · introduce
  - W7 #1 · ACT@PLAN-07//keys · OP@PLAN-07//ACT:keys//match-voter-account · introduce
  - W7 #2 · ACT@PLAN-07//identify · practice (guided)
  - W7 #2 · ACT@PLAN-07//identify · OP@PLAN-07//ACT:identify//mark-affected-row · practice (guided)
- **Late in mapped activities (earlier coverage unknown)** · LVL@CMP:locate-code//find-handler/basic · W7 #8 · ACT@LAB-07//EX-02//inspect · OP@LAB-07//EX-02//ACT:inspect//locate-handler · assume
  - W7 #9 · ACT@LAB-07//EX-02//join · OP@LAB-07//EX-02//ACT:join//trace-handler-write · practice (guided)
- **Covered** · CONCEPT@TOPIC:database//composite-key · W7 #8 · ACT@LAB-07//EX-02//inspect · OP@LAB-07//EX-02//ACT:inspect//select-key · assume
  - W7 #1 · ACT@PLAN-07//keys · introduce
  - W7 #1 · ACT@PLAN-07//keys · OP@PLAN-07//ACT:keys//match-voter-account · introduce
  - W7 #2 · ACT@PLAN-07//identify · practice (guided)
  - W7 #2 · ACT@PLAN-07//identify · OP@PLAN-07//ACT:identify//mark-affected-row · practice (guided)
- **Covered** · CONCEPT@TOPIC:database//composite-key · W7 #8 · EX@LAB-07//EX-02 · entry
  - W7 #1 · ACT@PLAN-07//keys · introduce
  - W7 #1 · ACT@PLAN-07//keys · OP@PLAN-07//ACT:keys//match-voter-account · introduce
  - W7 #2 · ACT@PLAN-07//identify · practice (guided)
  - W7 #2 · ACT@PLAN-07//identify · OP@PLAN-07//ACT:identify//mark-affected-row · practice (guided)
- **Late in mapped activities (earlier coverage unknown)** · LVL@CMP:locate-code//find-handler/basic · W7 #8 · EX@LAB-07//EX-02 · entry
  - W7 #9 · ACT@LAB-07//EX-02//join · OP@LAB-07//EX-02//ACT:join//trace-handler-write · practice (guided)
- **Covered** · PRIN@TOPIC:database//latest-accepted-update · W7 #11 · ACT@LAB-07//EX-03//predict · OP@LAB-07//EX-03//ACT:predict//identify-latest · assume
  - W1 #1 · ACT@PLAN-01//predict-latest-choice · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · introduce
  - W1 #2 · ACT@PLAN-01//dict-prediction · OP@PLAN-01//ACT:dict-prediction//dict-prediction · practice (guided)
  - W1 #7 · ACT@LAB-01//EX-02//trace · OP@LAB-01//EX-02//ACT:trace//trace · practice (guided)
  - W1 #7 · [CHECK@LAB-01//EX-02//overwrite](../plans/plan/PLAN-01/evidence.md#assessment-coverage) · assessment (guided)
  - W2 #7 · ACT@LAB-02//EX-02//trace · OP@LAB-02//EX-02//ACT:trace//trace · practice (guided)
  - W7 #3 · ACT@PLAN-07//history · practice (guided)
  - W7 #3 · ACT@PLAN-07//history · OP@PLAN-07//ACT:history//tally-updates-separately · practice (guided)
  - W7 #8 · ACT@LAB-07//EX-02//inspect · OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · practice (independent)
  - W7 #10 · [CHECK@LAB-07//EX-02//filter-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage) · assessment (guided)
  - W8 order unknown · [CHECK@QUIZ-08//q1](../plans/plan/PLAN-08/README.md#overview) · assessment (independent)
  - W9 order unknown · [CHECK@QUIZ-09//q5](../plans/plan/PLAN-09/README.md#overview) · assessment (independent)
  - W10 #0 · Lecture · introduce
- **Covered** · PRIN@TOPIC:database//latest-accepted-update · W7 #11 · EX@LAB-07//EX-03 · entry
  - W1 #1 · ACT@PLAN-01//predict-latest-choice · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · introduce
  - W1 #2 · ACT@PLAN-01//dict-prediction · OP@PLAN-01//ACT:dict-prediction//dict-prediction · practice (guided)
  - W1 #7 · ACT@LAB-01//EX-02//trace · OP@LAB-01//EX-02//ACT:trace//trace · practice (guided)
  - W1 #7 · [CHECK@LAB-01//EX-02//overwrite](../plans/plan/PLAN-01/evidence.md#assessment-coverage) · assessment (guided)
  - W2 #7 · ACT@LAB-02//EX-02//trace · OP@LAB-02//EX-02//ACT:trace//trace · practice (guided)
  - W7 #3 · ACT@PLAN-07//history · practice (guided)
  - W7 #3 · ACT@PLAN-07//history · OP@PLAN-07//ACT:history//tally-updates-separately · practice (guided)
  - W7 #8 · ACT@LAB-07//EX-02//inspect · OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · practice (independent)
  - W7 #10 · [CHECK@LAB-07//EX-02//filter-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage) · assessment (guided)
  - W8 order unknown · [CHECK@QUIZ-08//q1](../plans/plan/PLAN-08/README.md#overview) · assessment (independent)
  - W9 order unknown · [CHECK@QUIZ-09//q5](../plans/plan/PLAN-09/README.md#overview) · assessment (independent)
  - W10 #0 · Lecture · introduce
- **Covered** · PRIN@TOPIC:database//moving-preserves-total · W7 #14 · ACT@LAB-07//EX-04//choose · OP@LAB-07//EX-04//ACT:choose//fix-total · assume
  - W7 #5 · ACT@PLAN-07//group · introduce
  - W7 #6 · ACT@PLAN-07//forecast-counts · practice (guided)
  - W7 #6 · ACT@PLAN-07//forecast-counts · OP@PLAN-07//ACT:forecast-counts//predict-groups · practice (guided)
  - W8 order unknown · [CHECK@QUIZ-08//q2](../plans/plan/PLAN-08/README.md#overview) · assessment (independent)
  - W8 order unknown · [CHECK@QUIZ-08//q3](../plans/plan/PLAN-08/README.md#overview) · assessment (independent)
- **Covered** · PRIN@TOPIC:database//moving-preserves-total · W7 #14 · EX@LAB-07//EX-04 · entry
  - W7 #5 · ACT@PLAN-07//group · introduce
  - W7 #6 · ACT@PLAN-07//forecast-counts · practice (guided)
  - W7 #6 · ACT@PLAN-07//forecast-counts · OP@PLAN-07//ACT:forecast-counts//predict-groups · practice (guided)
  - W8 order unknown · [CHECK@QUIZ-08//q2](../plans/plan/PLAN-08/README.md#overview) · assessment (independent)
  - W8 order unknown · [CHECK@QUIZ-08//q3](../plans/plan/PLAN-08/README.md#overview) · assessment (independent)
- **Covered** · CONCEPT@TOPIC:testing//test-oracle · W7 #15 · ACT@LAB-07//EX-04//judge · OP@LAB-07//EX-04//ACT:judge//set-oracle · assume
  - W7 #6 · ACT@PLAN-07//forecast-counts · practice (guided)
  - W7 #6 · ACT@PLAN-07//forecast-counts · OP@PLAN-07//ACT:forecast-counts//predict-groups · practice (guided)
  - W7 #6 · ACT@PLAN-07//forecast-counts · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · practice (independent)
  - W7 #14 · ACT@LAB-07//EX-04//choose · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · practice (guided)
  - W7 #16 · [CHECK@LAB-07//EX-04//repeat-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage) · assessment (guided)
  - W7 #16 · [CHECK@LAB-07//EX-04//claim](../plans/plan/PLAN-07/evidence.md#assessment-coverage) · assessment (unknown)
  - W8 #0 · Lecture · introduce
  - W9 order unknown · [CHECK@QUIZ-09//q2](../plans/plan/PLAN-09/README.md#overview) · assessment (independent)

### Demand paths

- **Direct · unknown** · planned · LVL@CMP:trace-behavior//compare-trace/basic · [W7](../plans/plan/PLAN-07/README.md) · quiz · CHECK@QUIZ-07//q4 · operation OP@QUIZ-07//CHECK:q4//select · timing quiz-start · check · performance apply · guidance independent · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [68](#opportunity-68), [92](#opportunity-92) · Later [263](#opportunity-263)
- **Direct · unknown** · planned · CONCEPT@TOPIC:access//authorization · [W7](../plans/plan/PLAN-07/README.md) · quiz · CHECK@QUIZ-07//q5 · operation OP@QUIZ-07//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W5 · Introduced earlier · Preparation unknown · Earlier [198](#opportunity-198)
- **Direct · unknown** · planned · CONCEPT@TOPIC:database//composite-key · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//identify · activity identify · practise · performance unknown · guidance guided · First introduction W7 × 2 · Introduced earlier · Preparation unknown · Earlier [212](#opportunity-212), [213](#opportunity-213) · Order unknown [215](#opportunity-215)
- **Direct · unknown** · planned · CONCEPT@TOPIC:database//composite-key · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//identify · activity identify · operation OP@PLAN-07//ACT:identify//mark-affected-row · practise · performance unknown · guidance guided · Show two accounts with the same display name.
  Ask for a reason before revealing the key. · knowledge explain, apply · First introduction W7 × 2 · Introduced earlier · Preparation unknown · Earlier [212](#opportunity-212), [213](#opportunity-213) · Order unknown [214](#opportunity-214)
- **Direct · unknown** · planned · CONCEPT@TOPIC:database//current-state-and-event-history · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [230](#opportunity-230) · Order unknown [218](#opportunity-218)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · practise · performance unknown · guidance guided · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48), [87](#opportunity-87) · Later [245](#opportunity-245), [292](#opportunity-292) · Order unknown [219](#opportunity-219)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · practise · performance unknown · guidance guided · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [230](#opportunity-230) · Order unknown [218](#opportunity-218)
- **Direct · unknown** · planned · CONCEPT@TOPIC:database//current-state-and-event-history · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · practise · performance unknown · guidance guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order. · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [230](#opportunity-230) · Order unknown [216](#opportunity-216)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · practise · performance unknown · guidance guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order. · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48), [87](#opportunity-87) · Later [245](#opportunity-245), [292](#opportunity-292) · Order unknown [217](#opportunity-217)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · practise · performance unknown · guidance guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order. · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7) · Later [230](#opportunity-230) · Order unknown [216](#opportunity-216)
- **Direct · unknown** · planned · CONCEPT@TOPIC:database//composite-key · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//filter-choices · assume · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
  Show how to refresh after a committed change. · knowledge apply · First introduction W7 × 2 · Introduced earlier · Preparation unknown · Earlier [212](#opportunity-212), [213](#opportunity-213), [214](#opportunity-214), [215](#opportunity-215)
- **Indirect · unknown** · planned · CMP:reconcile-metric · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//group · activity group · introduce · performance unknown · guidance unknown · form unspecified · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · unresolved endpoint · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CMP:diagnose-discrepancy · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · performance unknown · guidance guided · First introduction W10 · Prior introduction unknown · Preparation unknown · Later [287](#opportunity-287)
- **Indirect · unknown** · planned · CMP:diagnose-discrepancy · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · performance unknown · guidance guided · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [63](#opportunity-63), [200](#opportunity-200), [207](#opportunity-207), [209](#opportunity-209) · Later [283](#opportunity-283)
- **Direct · unknown** · planned · CONCEPT@TOPIC:testing//test-oracle · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · performance unknown · guidance guided · First introduction W8 · Prior introduction unknown · Preparation unknown · Later [267](#opportunity-267), [274](#opportunity-274) · Order unknown [239](#opportunity-239), [241](#opportunity-241)
- **Direct · unknown** · planned · PRIN@TOPIC:database//moving-preserves-total · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · performance unknown · guidance guided · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [231](#opportunity-231) · Order unknown [238](#opportunity-238)
- **Direct · unknown** · planned · PRIN@TOPIC:database//moving-preserves-total · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//predict-groups · practise · performance unknown · guidance guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · knowledge apply · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [231](#opportunity-231) · Order unknown [237](#opportunity-237)
- **Direct · unknown** · planned · CONCEPT@TOPIC:testing//test-oracle · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//predict-groups · practise · performance unknown · guidance guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · knowledge apply · First introduction W8 · Prior introduction unknown · Preparation unknown · Later [241](#opportunity-241), [267](#opportunity-267), [274](#opportunity-274) · Order unknown [236](#opportunity-236)
- **Direct · unknown** · planned · LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//trace-divergence · practise · performance unknown · guidance guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [150](#opportunity-150) · Later [265](#opportunity-265)
- **Direct · unknown** · planned · CONCEPT@TOPIC:testing//test-oracle · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · practise · performance unknown · guidance independent · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · knowledge apply · changed case · First introduction W8 · Prior introduction unknown · Preparation unknown · Earlier [239](#opportunity-239) · Later [267](#opportunity-267), [274](#opportunity-274) · Order unknown [236](#opportunity-236)
- **Direct · unknown** · planned · LVL@CMP:evaluate-check//find-escape/basic · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · practise · performance unknown · guidance independent · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · changed case · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//check-fixture/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//match-response/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:run-known-revision//check-fixture/basic · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-01//baseline-check · operation OP@LAB-07//EX-01//CHECK:baseline-check//show-polls · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [243](#opportunity-243)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//match-response/basic · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-01//baseline-check · operation OP@LAB-07//EX-01//CHECK:baseline-check//match-request · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [244](#opportunity-244)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · practise · performance unknown · guidance independent · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48), [87](#opportunity-87), [217](#opportunity-217), [219](#opportunity-219) · Later [292](#opportunity-292)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · practise · performance unknown · guidance independent · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7), [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · CONCEPT@TOPIC:database//composite-key · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//select-key · assume · performance unknown · guidance unknown · knowledge apply · First introduction W7 × 2 · Introduced earlier · Preparation unknown · Earlier [212](#opportunity-212), [213](#opportunity-213), [214](#opportunity-214), [215](#opportunity-215)
- **Direct · unknown** · planned · TOOL@TOPIC:database//psql · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · practise · practises · LVL@CMP:inspect-stored-state//query-psql/intermediate · performance unknown · guidance independent · changed case · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//query-psql/intermediate · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · practise · performance unknown · guidance independent · changed case · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:database//psql · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · practise · practises · LVL@CMP:inspect-stored-state//query-psql/basic · performance unknown · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Later [251](#opportunity-251) · Order unknown [259](#opportunity-259)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//query-psql/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · practise · performance unknown · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Later [252](#opportunity-252) · Order unknown [260](#opportunity-260)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//compare-rows/intermediate · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · practise · performance unknown · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:locate-code//find-handler/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//locate-handler · assume · performance unknown · guidance unknown · First introduction — · Prior introduction unknown · Preparation unknown · Later [255](#opportunity-255)
- **Direct · unknown** · planned · TOOL@TOPIC:database//psql · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · practises · LVL@CMP:inspect-stored-state//query-psql/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [248](#opportunity-248) · Order unknown [259](#opportunity-259)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//query-psql/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [249](#opportunity-249) · Order unknown [260](#opportunity-260)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//compare-rows/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · performance unknown · guidance guided · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [139](#opportunity-139), [142](#opportunity-142), [161](#opportunity-161), [167](#opportunity-167), [228](#opportunity-228)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//match-events/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//match-request-id · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:locate-code//find-handler/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//trace-handler-write · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:locate-code//follow-calls/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//follow-results-handler · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:reconcile-metric//recompute-metric/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//compare-displayed-counts · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [262](#opportunity-262), [264](#opportunity-264)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//match-events/basic · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-02//filter-demo · operation OP@LAB-07//EX-02//CHECK:filter-demo//match-switch · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [254](#opportunity-254)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//compare-rows/basic · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-02//filter-demo · operation OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices · check · performance unknown · guidance guided · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [139](#opportunity-139), [142](#opportunity-142), [161](#opportunity-161), [167](#opportunity-167), [228](#opportunity-228), [253](#opportunity-253)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-02//filter-demo · operation OP@LAB-07//EX-02//CHECK:filter-demo//explain-counts · check · performance unknown · guidance guided · knowledge explain · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48), [87](#opportunity-87), [217](#opportunity-217), [219](#opportunity-219), [245](#opportunity-245) · Later [292](#opportunity-292)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-02//filter-demo · operation OP@LAB-07//EX-02//CHECK:filter-demo//explain-counts · check · performance unknown · guidance guided · knowledge explain · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7), [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//predict · exercise EX-03 · activity predict · operation OP@LAB-07//EX-03//ACT:predict//identify-latest · assume · performance unknown · guidance unknown · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48), [87](#opportunity-87), [217](#opportunity-217), [219](#opportunity-219) · Later [292](#opportunity-292) · Order unknown [245](#opportunity-245)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//predict · exercise EX-03 · activity predict · operation OP@LAB-07//EX-03//ACT:predict//identify-latest · assume · performance unknown · guidance unknown · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7), [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · LVL@CMP:diagnose-discrepancy//compare-causes/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//predict · exercise EX-03 · activity predict · operation OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · practise · performance unknown · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · TOOL@TOPIC:database//psql · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · practise · practises · LVL@CMP:inspect-stored-state//query-psql/basic · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [248](#opportunity-248), [251](#opportunity-251)
- **Direct · unknown** · planned · LVL@CMP:inspect-stored-state//query-psql/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Order unknown [249](#opportunity-249), [252](#opportunity-252)
- **Direct · unknown** · planned · LVL@CMP:reconcile-metric//match-population/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · practise · performance unknown · guidance guided · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [234](#opportunity-234)
- **Direct · unknown** · planned · LVL@CMP:reconcile-metric//recompute-metric/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Later [264](#opportunity-264) · Order unknown [257](#opportunity-257)
- **Direct · unknown** · planned · LVL@CMP:trace-behavior//compare-trace/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · practise · performance unknown · guidance guided · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [68](#opportunity-68), [92](#opportunity-92)
- **Direct · unknown** · planned · LVL@CMP:reconcile-metric//recompute-metric/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [262](#opportunity-262) · Order unknown [257](#opportunity-257)
- **Direct · unknown** · planned · LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [150](#opportunity-150), [240](#opportunity-240)
- **Direct · unknown** · planned · LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:reconcile-metric//match-population/basic · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-03//replay-demo · operation OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs · check · performance unknown · guidance guided · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [234](#opportunity-234), [261](#opportunity-261)
- **Direct · unknown** · planned · LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-03//replay-demo · operation OP@LAB-07//EX-03//CHECK:replay-demo//compare-tallies · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [150](#opportunity-150), [240](#opportunity-240), [265](#opportunity-265)
- **Direct · unknown** · planned · PRIN@TOPIC:database//moving-preserves-total · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//fix-total · assume · performance unknown · guidance unknown · knowledge apply · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [231](#opportunity-231), [237](#opportunity-237), [238](#opportunity-238)
- **Direct · unknown** · planned · CONCEPT@TOPIC:testing//test-oracle · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · practise · performance unknown · guidance guided · knowledge apply · First introduction W8 · Prior introduction unknown · Preparation unknown · Earlier [236](#opportunity-236), [239](#opportunity-239), [241](#opportunity-241) · Later [274](#opportunity-274)
- **Direct · unknown** · planned · LVL@CMP:evaluate-repairs//predict-patches/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CONCEPT@TOPIC:testing//test-oracle · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//set-oracle · assume · performance unknown · guidance unknown · knowledge apply · First introduction W8 · Prior introduction unknown · Preparation unknown · Earlier [236](#opportunity-236), [239](#opportunity-239), [241](#opportunity-241), [267](#opportunity-267) · Later [274](#opportunity-274)
- **Direct · unknown** · planned · LVL@CMP:evaluate-repairs//compare-runs/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//run-both-functions · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:evaluate-repairs//judge-criteria/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:judge-compliance//judge-observations/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:evaluate-check//strengthen-check/basic · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//vary · exercise EX-04 · activity vary · operation OP@LAB-07//EX-04//ACT:vary//predict-partner-output · practise · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CONCEPT@TOPIC:testing//test-oracle · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-04//repeat-demo · operation OP@LAB-07//EX-04//CHECK:repeat-demo//predict-counts · check · performance unknown · guidance guided · knowledge apply · First introduction W8 · Prior introduction unknown · Preparation unknown · Earlier [236](#opportunity-236), [239](#opportunity-239), [241](#opportunity-241), [267](#opportunity-267) · Later [274](#opportunity-274)
- **Direct · unknown** · planned · LVL@CMP:evaluate-check//find-escape/basic · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-04//repeat-demo · operation OP@LAB-07//EX-04//CHECK:repeat-demo//compare-candidates · check · performance unknown · guidance guided · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [242](#opportunity-242)
- **Direct · unknown** · planned · CONCEPT@TOPIC:testing//test-oracle · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-04//claim · operation OP@LAB-07//EX-04//CHECK:claim//bound-claim · check · performance unknown · guidance unknown · knowledge explain · First introduction W8 · Prior introduction unknown · Preparation unknown · Earlier [236](#opportunity-236), [239](#opportunity-239), [241](#opportunity-241), [267](#opportunity-267) · Later [274](#opportunity-274)
- **Direct · unknown** · planned · LVL@CMP:evaluate-check//find-escape/basic · [W7](../plans/plan/PLAN-07/README.md) · assessment · CHECK@LAB-07//EX-04//claim · operation OP@LAB-07//EX-04//CHECK:claim//bound-claim · check · performance unknown · guidance unknown · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [242](#opportunity-242)
- **Direct · unknown** · planned · CMP:judge-compliance · [W7](../plans/plan/PLAN-07/README.md) · software-project · 2026 verification · timing unknown · practise · performance apply · guidance unknown · Verify acceptance criteria before merge · Maintain affected tests.
  The local exercise compares functions only. · [merge checks](../external.md#merge-checks) · First introduction W10 · Prior introduction unknown · Preparation unknown · Earlier [210](#opportunity-210) · Later [280](#opportunity-280), [289](#opportunity-289)

## Week 8

[Weekly evidence](../plans/plan/PLAN-08/evidence.md)

### Entry assumptions

- CMP:interpret-ci-run · Earlier workflow inspection expected.
  Independent interpretation of a job report remains unverified. · design/plans/plan/PLAN-08/plan.ncl · requires (revision)
- CMP:evaluate-check · Prior tally comparison includes a distinguishing example.
  It cannot establish unaided case selection. · labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check

### Demand paths

- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W8](../plans/plan/PLAN-08/README.md) · quiz · CHECK@QUIZ-08//q1 · operation OP@QUIZ-08//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48), [87](#opportunity-87), [217](#opportunity-217), [219](#opportunity-219), [245](#opportunity-245) · Later [292](#opportunity-292)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W8](../plans/plan/PLAN-08/README.md) · quiz · CHECK@QUIZ-08//q1 · operation OP@QUIZ-08//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7), [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · PRIN@TOPIC:database//moving-preserves-total · [W8](../plans/plan/PLAN-08/README.md) · quiz · CHECK@QUIZ-08//q2 · operation OP@QUIZ-08//CHECK:q2//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [231](#opportunity-231), [237](#opportunity-237), [238](#opportunity-238)
- **Direct · unknown** · planned · PRIN@TOPIC:database//moving-preserves-total · [W8](../plans/plan/PLAN-08/README.md) · quiz · CHECK@QUIZ-08//q3 · operation OP@QUIZ-08//CHECK:q3//select · timing quiz-start · check · performance explain · guidance independent · knowledge recognize · First introduction W7 · Introduced earlier · Preparation unknown · Earlier [231](#opportunity-231), [237](#opportunity-237), [238](#opportunity-238)
- **Indirect · unknown** · planned · CMP:evaluate-check · [W8](../plans/plan/PLAN-08/README.md) · lecture · PLAN-08/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · First introduction W8 · Prior introduction unknown · Preparation unknown · Earlier [236](#opportunity-236), [239](#opportunity-239), [241](#opportunity-241), [267](#opportunity-267) · Order unknown [274](#opportunity-274)
- **Indirect · ok** · planned · CMP:interpret-ci-run · [W8](../plans/plan/PLAN-08/README.md) · lecture · PLAN-08/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:integration//ci-outcome · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · First introduction W2 · Introduced earlier · Preparation sufficient · Earlier [70](#opportunity-70) (match), [98](#opportunity-98)
- **Direct · unknown** · planned · CMP:interpret-ci-run · [W8](../plans/plan/PLAN-08/README.md) · software-project · 2026 release acceptance · timing unknown · practise · performance apply · guidance unknown · Verify protected-branch CI evidence · Run links, reports and documented exceptions required. · [continuous integration](../external.md#continuous-integration) · First introduction W8 · Prior introduction unknown · Preparation unknown · Order unknown [277](#opportunity-277)
- **Indirect · ok** · planned · CMP:interpret-ci-run · [W8](../plans/plan/PLAN-08/README.md) · software-project · 2026 release acceptance · timing unknown · practise · performance apply · guidance unknown · Verify protected-branch CI evidence · Run links, reports and documented exceptions required. · [continuous integration](../external.md#continuous-integration) · → CONCEPT@TOPIC:integration//ci-outcome · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · First introduction W2 · Introduced earlier · Preparation sufficient · Earlier [70](#opportunity-70) (match), [98](#opportunity-98)
- **Direct · unknown** · planned · CMP:judge-compliance · [W8](../plans/plan/PLAN-08/README.md) · software-project · 2026 release acceptance · timing unknown · practise · performance apply · guidance unknown · Document customer acceptance runs · Three active scenarios.
  One browser replay samples only a single journey. · [acceptance testing](../external.md#acceptance-testing) · First introduction W10 · Prior introduction unknown · Preparation unknown · Earlier [210](#opportunity-210), [273](#opportunity-273) · Later [289](#opportunity-289)

## Week 9

[Weekly evidence](../plans/plan/PLAN-09/evidence.md)

### Entry assumptions

- CMP:trace-behavior · Prior staging and handler work expected.
  Timeout correlation without a response remains unverified. · design/plans/plan/PLAN-09/plan.ncl · requires
- TOOL@TOPIC:integration//git · Select a revision check only if evidence suggests stale deployment. · design/delivery/evaluate-evidence.md#L202-L206
- TOOL@TOPIC:containers/storage//docker · Select a service check if evidence suggests a stopped service.
  No universal Docker requirement. · design/delivery/evaluate-evidence.md#L202-L206

### Demand paths

- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//ci-outcome · [W9](../plans/plan/PLAN-09/README.md) · quiz · CHECK@QUIZ-09//q1 · operation OP@QUIZ-09//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [70](#opportunity-70), [98](#opportunity-98)
- **Direct · unknown** · planned · CONCEPT@TOPIC:testing//test-oracle · [W9](../plans/plan/PLAN-09/README.md) · quiz · CHECK@QUIZ-09//q2 · operation OP@QUIZ-09//CHECK:q2//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W8 · Introduced earlier · Preparation unknown · Earlier [236](#opportunity-236), [239](#opportunity-239), [241](#opportunity-241), [267](#opportunity-267), [274](#opportunity-274)
- **Direct · unknown** · planned · LVL@CMP:judge-compliance//judge-observations/basic · [W9](../plans/plan/PLAN-09/README.md) · quiz · CHECK@QUIZ-09//q3 · operation OP@QUIZ-09//CHECK:q3//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [271](#opportunity-271)
- **Direct · unknown** · planned · LVL@CMP:evaluate-repairs//judge-criteria/basic · [W9](../plans/plan/PLAN-09/README.md) · quiz · CHECK@QUIZ-09//q4 · operation OP@QUIZ-09//CHECK:q4//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [270](#opportunity-270)
- **Direct · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W9](../plans/plan/PLAN-09/README.md) · quiz · CHECK@QUIZ-09//q5 · operation OP@QUIZ-09//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [9](#opportunity-9), [12](#opportunity-12), [48](#opportunity-48), [87](#opportunity-87), [217](#opportunity-217), [219](#opportunity-219), [245](#opportunity-245) · Later [292](#opportunity-292)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W9](../plans/plan/PLAN-09/README.md) · quiz · CHECK@QUIZ-09//q5 · operation OP@QUIZ-09//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7), [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Indirect · unknown** · planned · CMP:reconcile-metric · [W9](../plans/plan/PLAN-09/README.md) · lecture · PLAN-09/lecture · introduce · performance unknown · guidance unknown · form unspecified · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · unresolved endpoint · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · CMP:communicate-evidence · [W9](../plans/plan/PLAN-09/README.md) · software-project · Customer trial · timing unknown · practise · performance apply · guidance unknown · Record customer use and turn reported problems into traceable actions · Historical trial expectation.
  Telemetry can support follow-up without establishing the customer's experience. · [customer trial](../external.md#customer-trial) · First introduction W10 · Prior introduction unknown · Preparation unknown · Earlier [112](#opportunity-112), [169](#opportunity-169) · Later [291](#opportunity-291), [293](#opportunity-293), [294](#opportunity-294)

## Week 10

[Weekly evidence](../plans/plan/PLAN-10/evidence.md)

### Entry assumptions

- CMP:trace-behavior · Prior handler investigation expected.
  No diagnostic of independent boundary selection. · design/plans/plan/PLAN-10/plan.ncl · requires, check
- CMP:evaluate-repairs · Earlier counting and quality practice precede the workshop.
  Supplied examples do not establish independent case design. · design/plans/plan/PLAN-10/plan.ncl · requires, outcomes.expected.scope

### Demand paths

- **Direct · unknown** · planned · LVL@CMP:trace-behavior//match-events/basic · [W10](../plans/plan/PLAN-10/README.md) · quiz · CHECK@QUIZ-10//q1 · operation OP@QUIZ-10//CHECK:q1//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [254](#opportunity-254)
- **Direct · unknown** · planned · LVL@CMP:reconcile-metric//group-records/basic · [W10](../plans/plan/PLAN-10/README.md) · quiz · CHECK@QUIZ-10//q2 · operation OP@QUIZ-10//CHECK:q2//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown
- **Direct · unknown** · planned · LVL@CMP:judge-compliance//judge-observations/basic · [W10](../plans/plan/PLAN-10/README.md) · quiz · CHECK@QUIZ-10//q4 · operation OP@QUIZ-10//CHECK:q4//select · timing quiz-start · check · performance apply · guidance independent · First introduction — · Prior introduction unknown · Preparation unknown · Earlier [271](#opportunity-271)
- **Direct · unknown** · planned · CONCEPT@TOPIC:integration//ci-outcome · [W10](../plans/plan/PLAN-10/README.md) · quiz · CHECK@QUIZ-10//q5 · operation OP@QUIZ-10//CHECK:q5//select · timing quiz-start · check · performance apply · guidance independent · knowledge apply · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [70](#opportunity-70), [98](#opportunity-98)
- **Indirect · unknown** · planned · CMP:diagnose-discrepancy · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · First introduction W2 · Introduced earlier · Preparation unknown · Earlier [63](#opportunity-63), [200](#opportunity-200), [207](#opportunity-207), [209](#opportunity-209), [283](#opportunity-283)
- **Indirect · unknown** · planned · CMP:evaluate-check · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · First introduction W8 · Introduced earlier · Preparation unknown · Earlier [236](#opportunity-236), [239](#opportunity-239), [241](#opportunity-241), [267](#opportunity-267), [274](#opportunity-274)
- **Indirect · unknown** · planned · PRIN@TOPIC:database//latest-accepted-update · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · First introduction W1 · Introduced earlier · Preparation unknown · Earlier [7](#opportunity-7), [216](#opportunity-216), [218](#opportunity-218), [230](#opportunity-230)
- **Direct · unknown** · planned · CMP:communicate-evidence · [W10](../plans/plan/PLAN-10/README.md) · software-project · 2026 bug report · timing unknown · practise · performance apply · guidance unknown · Document reproducible steps, environment, expected and actual behavior and fix criteria · Template requirement.
  No prior proficiency inferred. · [bug reports](../external.md#bug-reports) · First introduction W10 · Prior introduction unknown · Preparation unknown · Earlier [112](#opportunity-112), [169](#opportunity-169), [285](#opportunity-285) · Later [294](#opportunity-294) · Order unknown [291](#opportunity-291)

## Week 11

[Weekly evidence](../plans/plan/PLAN-11/evidence.md)

### Entry assumptions

- CMP:run-known-revision · Have the frozen Week 10 revision and fixture ready before the individual slot.
  No incoming diagnostic. · design/assessment/exam.md#lab-11-timing-sheet
- Keep replay edits separate from the frozen submission · Use original inputs and both repairs while preserving submitted work. · design/plans/plan/PLAN-11/plan.ncl · software-requirements

### Demand paths

- **Direct · unknown** · planned · CMP:communicate-evidence · [W11](../plans/plan/PLAN-11/README.md) · software-project · 2026 customer handover · timing unknown · practise · performance explain · guidance unknown · Communicate troubleshooting guidance and known limitations · Historical customer-facing documentation requirement.
  Oral reasoning samples only part of this work. · [customer handover](../external.md#customer-handover) · First introduction W10 · Introduced earlier · Preparation unknown · Earlier [112](#opportunity-112), [169](#opportunity-169), [285](#opportunity-285), [291](#opportunity-291), [293](#opportunity-293)
- **Direct · unknown** · planned · Keep replay edits separate from the frozen submission · [W11](../plans/plan/PLAN-11/README.md) · exam · Before the individual slot · timing unknown · assume · performance procedure · guidance unknown · Isolate the replay workspace · No fixed pre-session deadline or student provisioning procedure. · design/plans/plan/PLAN-11/plan.ncl · software-requirements · unresolved endpoint · First introduction — · Prior introduction unknown · Preparation unknown

## Introduction-only warnings

- CMP:explain-transformation · planned · W1 · [2](#opportunity-2), [206](#opportunity-206)
- CMP:prepare-change · planned · W2 · [61](#opportunity-61)
- CMP:verify-access-rule · planned · W5 · [199](#opportunity-199)
- CMP:locate-code · planned · W5 · [201](#opportunity-201), [205](#opportunity-205)
- TOOL@TOPIC:backend//python-debugger · planned · W5 · [202](#opportunity-202), [208](#opportunity-208)
- TOOL@TOPIC:database//pgadmin · planned · W7 × 2 · [211](#opportunity-211), [221](#opportunity-221), [224](#opportunity-224), [226](#opportunity-226), [232](#opportunity-232)
- CMP:inspect-stored-state · planned · W7 · [220](#opportunity-220)
- LVL@CMP:inspect-stored-state//query-pgadmin/basic · planned · W7 · [222](#opportunity-222), [225](#opportunity-225), [227](#opportunity-227), [233](#opportunity-233)
- LVL@CMP:inspect-stored-state//select-record/basic · planned · W7 · [223](#opportunity-223)
- CMP:reconcile-metric · planned · W7 · [229](#opportunity-229), [282](#opportunity-282)
- CONCEPT@TOPIC:testing//measurement-boundary · planned · W8 · [275](#opportunity-275), [281](#opportunity-281)
- CMP:evaluate-check · planned · W8 · [276](#opportunity-276), [290](#opportunity-290)
- TOOL@TOPIC:testing//pytest · planned · W8 · [278](#opportunity-278)
- CMP:reproduce-discrepancy · planned · W10 · [286](#opportunity-286)
- CMP:evaluate-repairs · planned · W10 · [288](#opportunity-288)

## Teaching opportunities

### Opportunity 1

CMP:run-known-revision · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · PLAN-01/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 2

CMP:explain-transformation · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · PLAN-01/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 3

TOOL@TOPIC:devshell//nix · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · PLAN-01/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 4

TOOL@TOPIC:python//python-interpreter · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · PLAN-01/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 5

TOOL@TOPIC:shell//terminal-and-shell · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · PLAN-01/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 6

TOOL@TOPIC:integration//git · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · PLAN-01/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 7

CONCEPT@TOPIC:database//current-state-and-event-history · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//predict-latest-choice · activity predict-latest-choice · operation OP@PLAN-01//ACT:predict-latest-choice//history · introduce · performance unknown · guidance unknown · Model a trace row before and after the overwrite. · instructor demonstration

### Opportunity 8

CONCEPT@TOPIC:python//dictionary · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//predict-latest-choice · activity predict-latest-choice · operation OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · introduce · performance unknown · guidance unknown · Model a trace row before and after the overwrite. · instructor demonstration

### Opportunity 9

PRIN@TOPIC:database//latest-accepted-update · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//predict-latest-choice · activity predict-latest-choice · operation OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · introduce · performance unknown · guidance unknown · Model a trace row before and after the overwrite. · instructor demonstration

### Opportunity 10

LVL@CMP:explain-transformation//predict-values/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//predict-latest-choice · activity predict-latest-choice · operation OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · introduce · performance unknown · guidance unknown · Model a trace row before and after the overwrite. · instructor demonstration

### Opportunity 11

CONCEPT@TOPIC:python//dictionary · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//dict-prediction · activity dict-prediction · operation OP@PLAN-01//ACT:dict-prediction//dict-prediction · practise · performance unknown · guidance guided · Supply the loop and blank trace rows. · knowledge apply

### Opportunity 12

PRIN@TOPIC:database//latest-accepted-update · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//dict-prediction · activity dict-prediction · operation OP@PLAN-01//ACT:dict-prediction//dict-prediction · practise · performance unknown · guidance guided · Supply the loop and blank trace rows. · knowledge apply

### Opportunity 13

LVL@CMP:explain-transformation//predict-values/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//dict-prediction · activity dict-prediction · operation OP@PLAN-01//ACT:dict-prediction//dict-prediction · practise · performance unknown · guidance guided · Supply the loop and blank trace rows.

### Opportunity 14

CONCEPT@TOPIC:shell//shell-session · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//shell-versus-host · activity shell-versus-host · operation OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · introduce · performance unknown · guidance unknown · Project both paths and the status immediately after each command. · instructor demonstration

### Opportunity 15

CONCEPT@TOPIC:shell//path · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//shell-versus-host · activity shell-versus-host · operation OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · introduce · performance unknown · guidance unknown · Project both paths and the status immediately after each command. · instructor demonstration

### Opportunity 16

CONCEPT@TOPIC:devshell//devshell · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//shell-versus-host · activity shell-versus-host · operation OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · introduce · performance unknown · guidance unknown · Project both paths and the status immediately after each command. · instructor demonstration

### Opportunity 17

CONCEPT@TOPIC:shell//standard-streams · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//shell-versus-host · activity shell-versus-host · operation OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · introduce · performance unknown · guidance unknown · Project both paths and the status immediately after each command. · instructor demonstration

### Opportunity 18

CONCEPT@TOPIC:shell//exit-status · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//shell-versus-host · activity shell-versus-host · operation OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · introduce · performance unknown · guidance unknown · Project both paths and the status immediately after each command. · instructor demonstration

### Opportunity 19

LVL@CMP:run-known-revision//interpret-run/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//shell-versus-host · activity shell-versus-host · operation OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · introduce · performance unknown · guidance unknown · Project both paths and the status immediately after each command. · instructor demonstration

### Opportunity 20

LVL@CMP:run-known-revision//identify-checkout/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//fresh-checkout · activity fresh-checkout · operation OP@PLAN-01//ACT:fresh-checkout//verify-source · introduce · performance unknown · guidance unknown · Show both streams and reset the change in view. · instructor demonstration

### Opportunity 21

LVL@CMP:prepare-change//review-diff/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//fresh-checkout · activity fresh-checkout · operation OP@PLAN-01//ACT:fresh-checkout//verify-source · introduce · performance unknown · guidance unknown · Show both streams and reset the change in view. · instructor demonstration

### Opportunity 22

CONCEPT@TOPIC:shell//standard-streams · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//fresh-checkout · activity fresh-checkout · operation OP@PLAN-01//ACT:fresh-checkout//fresh-checkout · introduce · performance unknown · guidance unknown · Show both streams and reset the change in view. · instructor demonstration

### Opportunity 23

CONCEPT@TOPIC:shell//exit-status · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//fresh-checkout · activity fresh-checkout · operation OP@PLAN-01//ACT:fresh-checkout//fresh-checkout · introduce · performance unknown · guidance unknown · Show both streams and reset the change in view. · instructor demonstration

### Opportunity 24

LVL@CMP:run-known-revision//start-and-check/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lecture · ACT@PLAN-01//fresh-checkout · activity fresh-checkout · operation OP@PLAN-01//ACT:fresh-checkout//fresh-checkout · introduce · performance unknown · guidance unknown · Show both streams and reset the change in view. · instructor demonstration

### Opportunity 25

TOOL@TOPIC:shell//terminal-and-shell · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//run-command/basic · performance unknown · guidance guided

### Opportunity 26

TOOL@TOPIC:shell//terminal-and-shell · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//activate-shell/basic · performance unknown · guidance guided

### Opportunity 27

TOOL@TOPIC:devshell//nix · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//activate-shell/basic · performance unknown · guidance guided

### Opportunity 28

TOOL@TOPIC:shell//terminal-and-shell · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//verify-runtime/basic · performance unknown · guidance guided

### Opportunity 29

TOOL@TOPIC:python//python-interpreter · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · practises · LVL@CMP:run-known-revision//verify-runtime/basic · performance unknown · guidance guided

### Opportunity 30

CONCEPT@TOPIC:shell//shell-session · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 31

CONCEPT@TOPIC:shell//path · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 32

CONCEPT@TOPIC:devshell//devshell · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 33

LVL@CMP:run-known-revision//run-command/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided

### Opportunity 34

LVL@CMP:run-known-revision//activate-shell/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided

### Opportunity 35

LVL@CMP:run-known-revision//verify-runtime/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided

### Opportunity 36

LVL@CMP:run-known-revision//start-and-check/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided

### Opportunity 37

LVL@CMP:run-known-revision//identify-checkout/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//checkout · practise · performance unknown · guidance guided

### Opportunity 38

TOOL@TOPIC:containers/storage//docker · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//docker-version · practise · practises · LVL@CMP:run-known-revision//read-docker-version/basic · performance unknown · guidance guided

### Opportunity 39

LVL@CMP:run-known-revision//read-docker-version/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//checkout · exercise EX-01 · activity checkout · operation OP@LAB-01//EX-01//ACT:checkout//docker-version · practise · performance unknown · guidance guided

### Opportunity 40

TOOL@TOPIC:shell//terminal-and-shell · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · practises · LVL@CMP:run-known-revision//activate-shell/basic · performance unknown · guidance guided

### Opportunity 41

TOOL@TOPIC:devshell//nix · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · practises · LVL@CMP:run-known-revision//activate-shell/basic · performance unknown · guidance guided

### Opportunity 42

CONCEPT@TOPIC:shell//shell-session · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 43

CONCEPT@TOPIC:shell//path · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 44

CONCEPT@TOPIC:devshell//devshell · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 45

LVL@CMP:run-known-revision//activate-shell/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided

### Opportunity 46

LVL@CMP:run-known-revision//start-and-check/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-01//recover · exercise EX-01 · activity recover · operation OP@LAB-01//EX-01//ACT:recover//recover · practise · performance unknown · guidance guided

### Opportunity 47

CONCEPT@TOPIC:python//dictionary · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-01//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 48

PRIN@TOPIC:database//latest-accepted-update · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-01//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 49

LVL@CMP:explain-transformation//predict-values/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-01//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided

### Opportunity 50

TOOL@TOPIC:shell//terminal-and-shell · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · practises · LVL@CMP:run-known-revision//capture-process/basic · performance unknown · guidance guided

### Opportunity 51

CONCEPT@TOPIC:shell//standard-streams · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 52

CONCEPT@TOPIC:shell//exit-status · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 53

LVL@CMP:run-known-revision//capture-process/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · performance unknown · guidance guided

### Opportunity 54

LVL@CMP:run-known-revision//start-and-check/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//capture · exercise EX-03 · activity capture · operation OP@LAB-01//EX-03//ACT:capture//capture · practise · performance unknown · guidance guided

### Opportunity 55

CONCEPT@TOPIC:shell//standard-streams · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-01//EX-03//ACT:compare//compare · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 56

CONCEPT@TOPIC:shell//exit-status · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-01//EX-03//ACT:compare//compare · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 57

LVL@CMP:run-known-revision//interpret-run/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-01//EX-03//ACT:compare//compare · practise · performance unknown · guidance guided

### Opportunity 58

LVL@CMP:prepare-change//review-diff/basic · planned · [W1](../plans/plan/PLAN-01/README.md) · lab · ACT@LAB-01//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-01//EX-03//ACT:compare//compare · practise · performance unknown · guidance guided

### Opportunity 59

CMP:run-known-revision · planned · [W1](../plans/plan/PLAN-01/README.md) · software-project · 2026 expectations · timing unknown · practise · performance apply · guidance unknown · Verify a runnable foundation · Mocks allowed.
Local smoke testing covers only the tested environment. · [runnable foundation](../external.md#runnable-foundation)

### Opportunity 60

TOOL@TOPIC:integration//github · planned · [W1](../plans/plan/PLAN-01/README.md) · software-project · 2026 expectations · timing unknown · practise · performance apply · guidance unknown · Review a pull request · Each member must approve and comment.
Guided patch review alone cannot establish comment quality. · [individual contributions](../external.md#individual-contributions)

### Opportunity 61

CMP:prepare-change · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · PLAN-02/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 62

CMP:verify-deployment · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · PLAN-02/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 63

CMP:trace-behavior · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · PLAN-02/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 64

TOOL@TOPIC:browser//browser · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · PLAN-02/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 65

CONCEPT@TOPIC:integration//revision-identity · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//opening-incident · activity opening-incident · operation OP@PLAN-02//ACT:opening-incident//opening-incident · introduce · performance unknown · guidance unknown · Label the process start separately. · instructor demonstration

### Opportunity 66

TOOL@TOPIC:browser//browser · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//trace-link · activity trace-link · operation OP@PLAN-02//ACT:trace-link//trace-link · demonstrate · introduces · LVL@CMP:trace-behavior//follow-links/basic · performance unknown · guidance unknown · Highlight the mapping and tally independently. · instructor demonstration

### Opportunity 67

LVL@CMP:trace-behavior//follow-links/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//trace-link · activity trace-link · operation OP@PLAN-02//ACT:trace-link//trace-link · introduce · performance unknown · guidance unknown · Highlight the mapping and tally independently. · instructor demonstration

### Opportunity 68

LVL@CMP:trace-behavior//compare-trace/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//trace-link · activity trace-link · operation OP@PLAN-02//ACT:trace-link//trace-link · introduce · performance unknown · guidance unknown · Highlight the mapping and tally independently. · instructor demonstration

### Opportunity 69

CONCEPT@TOPIC:integration//protected-merge · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//prepare-change · activity prepare-change · operation OP@PLAN-02//ACT:prepare-change//prepare-change · introduce · performance unknown · guidance unknown · Mark event, ref, checkout and executed command. · instructor demonstration

### Opportunity 70

CONCEPT@TOPIC:integration//ci-outcome · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//prepare-change · activity prepare-change · operation OP@PLAN-02//ACT:prepare-change//prepare-change · introduce · performance unknown · guidance unknown · Mark event, ref, checkout and executed command. · instructor demonstration

### Opportunity 71

LVL@CMP:prepare-change//trace-approval/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//prepare-change · activity prepare-change · operation OP@PLAN-02//ACT:prepare-change//prepare-change · introduce · performance unknown · guidance unknown · Mark event, ref, checkout and executed command. · instructor demonstration

### Opportunity 72

LVL@CMP:interpret-ci-run//match-run/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//prepare-change · activity prepare-change · operation OP@PLAN-02//ACT:prepare-change//prepare-change · introduce · performance unknown · guidance unknown · Mark event, ref, checkout and executed command. · instructor demonstration

### Opportunity 73

TOOL@TOPIC:browser//browser · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//verify-deployment · activity verify-deployment · operation OP@PLAN-02//ACT:verify-deployment//verify-deployment · demonstrate · introduces · LVL@CMP:trace-behavior//follow-links/basic · performance unknown · guidance unknown · Display the SHA beside each returned poll. · instructor demonstration

### Opportunity 74

CONCEPT@TOPIC:integration//revision-identity · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//verify-deployment · activity verify-deployment · operation OP@PLAN-02//ACT:verify-deployment//verify-deployment · introduce · performance unknown · guidance unknown · Display the SHA beside each returned poll. · instructor demonstration

### Opportunity 75

LVL@CMP:trace-behavior//follow-links/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//verify-deployment · activity verify-deployment · operation OP@PLAN-02//ACT:verify-deployment//verify-deployment · introduce · performance unknown · guidance unknown · Display the SHA beside each returned poll. · instructor demonstration

### Opportunity 76

LVL@CMP:verify-deployment//match-build/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//verify-deployment · activity verify-deployment · operation OP@PLAN-02//ACT:verify-deployment//verify-deployment · introduce · performance unknown · guidance unknown · Display the SHA beside each returned poll. · instructor demonstration

### Opportunity 77

LVL@CMP:verify-deployment//replay-endpoint/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//verify-deployment · activity verify-deployment · operation OP@PLAN-02//ACT:verify-deployment//verify-deployment · introduce · performance unknown · guidance unknown · Display the SHA beside each returned poll. · instructor demonstration

### Opportunity 78

LVL@CMP:verify-deployment//report-findings/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//verify-deployment · activity verify-deployment · operation OP@PLAN-02//ACT:verify-deployment//verify-deployment · introduce · performance unknown · guidance unknown · Display the SHA beside each returned poll. · instructor demonstration

### Opportunity 79

CONCEPT@TOPIC:integration//protected-merge · planned · [W2](../plans/plan/PLAN-02/README.md) · lecture · ACT@PLAN-02//compare-direct-push · activity compare-direct-push · operation OP@PLAN-02//ACT:compare-direct-push//compare-direct-push · practise · performance unknown · guidance guided · Mark which steps require a second person. · knowledge apply

### Opportunity 80

TOOL@TOPIC:browser//browser · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · practises · LVL@CMP:trace-behavior//follow-links/basic · performance unknown · guidance guided

### Opportunity 81

CONCEPT@TOPIC:integration//revision-identity · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 82

LVL@CMP:trace-behavior//follow-links/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · performance unknown · guidance guided

### Opportunity 83

LVL@CMP:verify-deployment//compare-release/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · performance unknown · guidance guided

### Opportunity 84

LVL@CMP:reproduce-discrepancy//find-control/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-02//EX-01//ACT:baseline//baseline · practise · performance unknown · guidance guided

### Opportunity 85

TOOL@TOPIC:integration//git · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · practises · LVL@CMP:prepare-change//check-reversal/basic · performance unknown · guidance guided

### Opportunity 86

TOOL@TOPIC:browser//browser · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · practises · LVL@CMP:trace-behavior//follow-links/basic · performance unknown · guidance guided

### Opportunity 87

PRIN@TOPIC:database//latest-accepted-update · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 88

LVL@CMP:prepare-change//check-reversal/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided

### Opportunity 89

LVL@CMP:trace-behavior//follow-links/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided

### Opportunity 90

LVL@CMP:explain-transformation//check-execution/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided

### Opportunity 91

LVL@CMP:reproduce-discrepancy//replay-symptom/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided

### Opportunity 92

LVL@CMP:trace-behavior//compare-trace/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-02//trace · exercise EX-02 · activity trace · operation OP@LAB-02//EX-02//ACT:trace//trace · practise · performance unknown · guidance guided

### Opportunity 93

TOOL@TOPIC:integration//git · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · practises · LVL@CMP:prepare-change//stage-edits/basic · performance unknown · guidance guided

### Opportunity 94

TOOL@TOPIC:integration//github · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · practises · LVL@CMP:prepare-change//review-pull-request/basic · performance unknown · guidance guided

### Opportunity 95

TOOL@TOPIC:integration//github-actions · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · practises · LVL@CMP:interpret-ci-run//read-actions/basic · performance unknown · guidance guided

### Opportunity 96

CONCEPT@TOPIC:integration//revision-identity · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 97

CONCEPT@TOPIC:integration//protected-merge · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 98

CONCEPT@TOPIC:integration//ci-outcome · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 99

LVL@CMP:prepare-change//stage-edits/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided

### Opportunity 100

LVL@CMP:prepare-change//review-pull-request/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided

### Opportunity 101

LVL@CMP:interpret-ci-run//read-actions/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided

### Opportunity 102

LVL@CMP:prepare-change//review-diff/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided

### Opportunity 103

LVL@CMP:prepare-change//trace-approval/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided

### Opportunity 104

LVL@CMP:interpret-ci-run//match-run/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-03//review · exercise EX-03 · activity review · operation OP@LAB-02//EX-03//ACT:review//review · practise · performance unknown · guidance guided

### Opportunity 105

TOOL@TOPIC:browser//browser · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · practises · LVL@CMP:trace-behavior//follow-links/basic · performance unknown · guidance guided

### Opportunity 106

CONCEPT@TOPIC:integration//revision-identity · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 107

LVL@CMP:trace-behavior//follow-links/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided

### Opportunity 108

LVL@CMP:run-known-revision//identify-checkout/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided

### Opportunity 109

LVL@CMP:verify-deployment//match-build/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided

### Opportunity 110

LVL@CMP:verify-deployment//replay-endpoint/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided

### Opportunity 111

LVL@CMP:verify-deployment//report-findings/basic · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · ACT@LAB-02//EX-04//staging · exercise EX-04 · activity staging · operation OP@LAB-02//EX-04//ACT:staging//staging · practise · performance unknown · guidance guided

### Opportunity 112

CMP:communicate-evidence · planned · [W2](../plans/plan/PLAN-02/README.md) · lab · Week 2 boundary · timing week-end · practise · performance explain · guidance guided · Distinguish prediction, observation and interpretation · Example asks for the actual destination and last successful deployment revision. · design/assessment/assessment.md#example-report-entry-for-week-2

### Opportunity 113

TOOL@TOPIC:integration//git · planned · [W2](../plans/plan/PLAN-02/README.md) · software-project · 2026 individual contributions · timing unknown · practise · performance apply · guidance unknown · Push an individual commit · Historical individual requirement. · [individual contributions](../external.md#individual-contributions)

### Opportunity 114

TOOL@TOPIC:integration//github · planned · [W2](../plans/plan/PLAN-02/README.md) · software-project · 2026 individual contributions · timing unknown · practise · performance apply · guidance unknown · Open an issue-linked PR and approve a peer change · SWP also requires a meaningful comment.
SET approval metadata cannot establish its quality. · [individual contributions](../external.md#individual-contributions)

### Opportunity 115

CONCEPT@TOPIC:containers/storage//container-writable-layer · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · PLAN-03/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 116

CONCEPT@TOPIC:containers/storage//container-mount · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · PLAN-03/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 117

CONCEPT@TOPIC:containers/storage//named-volume · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · PLAN-03/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 118

PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · PLAN-03/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 119

PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · PLAN-03/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 120

LVL@CMP:recover-service//compare-instances/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//isolate · activity isolate · operation OP@PLAN-03//ACT:isolate//mark-stalled-service · introduce · performance unknown · guidance unknown · Use a different project and vote from the lab.
Mark each service start time. · instructor demonstration

### Opportunity 121

CONCEPT@TOPIC:containers/storage//container-writable-layer · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//layers · activity layers · operation OP@PLAN-03//ACT:layers//trace-writes · introduce · performance unknown · guidance unknown · Leave the layer and volume labels visible.
Separate container identity from process uptime. · instructor demonstration

### Opportunity 122

CONCEPT@TOPIC:containers/storage//container-mount · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//layers · activity layers · operation OP@PLAN-03//ACT:layers//trace-writes · introduce · performance unknown · guidance unknown · Leave the layer and volume labels visible.
Separate container identity from process uptime. · instructor demonstration

### Opportunity 123

CONCEPT@TOPIC:containers/storage//named-volume · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//layers · activity layers · operation OP@PLAN-03//ACT:layers//trace-writes · introduce · performance unknown · guidance unknown · Leave the layer and volume labels visible.
Separate container identity from process uptime. · instructor demonstration

### Opportunity 124

LVL@CMP:recover-service//map-write/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//layers · activity layers · operation OP@PLAN-03//ACT:layers//trace-writes · introduce · performance unknown · guidance unknown · Leave the layer and volume labels visible.
Separate container identity from process uptime. · instructor demonstration

### Opportunity 125

PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · practise · performance unknown · guidance guided · Collect individual predictions before pair discussion.
Reveal only the container IDs first. · knowledge explain, apply

### Opportunity 126

PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · planned · [W3](../plans/plan/PLAN-03/README.md) · lecture · ACT@PLAN-03//predict-source · activity predict-source · operation OP@PLAN-03//ACT:predict-source//compare-lookups · practise · performance unknown · guidance guided · Ask what evidence would distinguish a disconnected volume from deletion. · knowledge apply · changed case

### Opportunity 127

LVL@CMP:recover-service//capture-baseline/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · practise · performance unknown · guidance guided

### Opportunity 128

LVL@CMP:recover-service//capture-baseline/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//record-baseline · practise · performance unknown · guidance guided

### Opportunity 129

TOOL@TOPIC:containers/storage//docker-compose · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · practise · practises · LVL@CMP:recover-service//change-container/basic · performance unknown · guidance guided

### Opportunity 130

LVL@CMP:recover-service//change-container/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · practise · performance unknown · guidance guided

### Opportunity 131

LVL@CMP:recover-service//isolate-restart/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · practise · performance unknown · guidance guided

### Opportunity 132

LVL@CMP:recover-service//retry-save/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · performance unknown · guidance guided

### Opportunity 133

LVL@CMP:recover-service//compare-instances/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · performance unknown · guidance guided

### Opportunity 134

LVL@CMP:recover-service//verify-recovery/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · performance unknown · guidance guided

### Opportunity 135

CONCEPT@TOPIC:containers/storage//container-writable-layer · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 136

PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 137

PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 138

LVL@CMP:recover-service//compare-instances/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · performance unknown · guidance guided

### Opportunity 139

LVL@CMP:inspect-stored-state//compare-rows/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · performance unknown · guidance guided

### Opportunity 140

CONCEPT@TOPIC:containers/storage//container-writable-layer · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 141

LVL@CMP:recover-service//compare-instances/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · performance unknown · guidance guided

### Opportunity 142

LVL@CMP:inspect-stored-state//compare-rows/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · performance unknown · guidance guided

### Opportunity 143

TOOL@TOPIC:containers/storage//docker-compose · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · practise · practises · LVL@CMP:recover-service//change-container/basic · performance unknown · guidance guided

### Opportunity 144

LVL@CMP:recover-service//change-container/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · practise · performance unknown · guidance guided

### Opportunity 145

TOOL@TOPIC:containers/storage//docker · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · practises · LVL@CMP:recover-service//inspect-mount/basic · performance unknown · guidance guided

### Opportunity 146

CONCEPT@TOPIC:containers/storage//container-mount · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 147

CONCEPT@TOPIC:containers/storage//named-volume · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 148

LVL@CMP:recover-service//map-write/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided

### Opportunity 149

LVL@CMP:recover-service//inspect-mount/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided

### Opportunity 150

LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · performance unknown · guidance guided

### Opportunity 151

TOOL@TOPIC:containers/storage//docker · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · practises · LVL@CMP:recover-service//inspect-mount/basic · performance unknown · guidance guided

### Opportunity 152

CONCEPT@TOPIC:containers/storage//named-volume · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · performance unknown · guidance guided · knowledge recognize

### Opportunity 153

LVL@CMP:recover-service//map-write/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · performance unknown · guidance guided

### Opportunity 154

LVL@CMP:recover-service//compare-instances/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · performance unknown · guidance guided

### Opportunity 155

LVL@CMP:recover-service//inspect-mount/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · performance unknown · guidance guided

### Opportunity 156

TOOL@TOPIC:containers/storage//docker · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · practises · LVL@CMP:recover-service//inspect-mount/basic · performance unknown · guidance guided · changed case

### Opportunity 157

PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · knowledge apply · changed case

### Opportunity 158

LVL@CMP:recover-service//map-write/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · changed case

### Opportunity 159

LVL@CMP:recover-service//compare-instances/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · changed case

### Opportunity 160

LVL@CMP:recover-service//inspect-mount/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · changed case

### Opportunity 161

LVL@CMP:inspect-stored-state//compare-rows/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · performance unknown · guidance guided · changed case

### Opportunity 162

TOOL@TOPIC:containers/storage//docker · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · practises · LVL@CMP:recover-service//inspect-mount/basic · performance unknown · guidance guided

### Opportunity 163

PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 164

LVL@CMP:recover-service//map-write/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided

### Opportunity 165

LVL@CMP:recover-service//compare-instances/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided

### Opportunity 166

LVL@CMP:recover-service//inspect-mount/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided

### Opportunity 167

LVL@CMP:inspect-stored-state//compare-rows/basic · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · performance unknown · guidance guided

### Opportunity 168

CONCEPT@TOPIC:containers/storage//named-volume · planned · [W3](../plans/plan/PLAN-03/README.md) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//explain-retained-state · practise · performance unknown · guidance guided · knowledge explain

### Opportunity 169

CMP:communicate-evidence · planned · [W3](../plans/plan/PLAN-03/README.md) · software-project · Development process · timing unknown · practise · performance explain · guidance unknown · Document reproducible development setup · Containers are one option.
The lab can supply evidence about required mounts. · [development setup](../external.md#development-setup)

### Opportunity 170

CONCEPT@TOPIC:networking//loopback-address · planned · [W4](../plans/plan/PLAN-04/README.md) · lecture · PLAN-04/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 171

CONCEPT@TOPIC:networking//published-port · planned · [W4](../plans/plan/PLAN-04/README.md) · lecture · PLAN-04/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 172

PRIN@TOPIC:networking//loopback-only-publication · planned · [W4](../plans/plan/PLAN-04/README.md) · lecture · PLAN-04/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 173

TOOL@TOPIC:ssh//ssh · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · practise · practises · LVL@CMP:run-known-revision//connect-host/basic · performance unknown · guidance guided

### Opportunity 174

LVL@CMP:run-known-revision//connect-host/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · practise · performance unknown · guidance guided

### Opportunity 175

LVL@CMP:run-known-revision//identify-checkout/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · practise · performance unknown · guidance guided

### Opportunity 176

LVL@CMP:verify-deployment//compare-release/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · practise · performance unknown · guidance guided

### Opportunity 177

TOOL@TOPIC:networking//curl · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//request-loopback · practise · practises · LVL@CMP:localize-reachability-failure//probe-curl/basic · performance unknown · guidance guided

### Opportunity 178

LVL@CMP:localize-reachability-failure//probe-curl/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//request-loopback · practise · performance unknown · guidance guided

### Opportunity 179

TOOL@TOPIC:observability//openobserve · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · practises · LVL@CMP:trace-behavior//read-view/basic · performance unknown · guidance guided

### Opportunity 180

LVL@CMP:trace-behavior//read-view/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · performance unknown · guidance guided

### Opportunity 181

LVL@CMP:trace-behavior//correlate-response/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · performance unknown · guidance guided

### Opportunity 182

TOOL@TOPIC:networking//curl · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · practises · LVL@CMP:localize-reachability-failure//probe-curl/basic · performance unknown · guidance guided

### Opportunity 183

TOOL@TOPIC:observability//openobserve · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · practises · LVL@CMP:trace-behavior//read-view/basic · performance unknown · guidance guided

### Opportunity 184

PRIN@TOPIC:networking//loopback-only-publication · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 185

LVL@CMP:localize-reachability-failure//probe-curl/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided

### Opportunity 186

LVL@CMP:trace-behavior//read-view/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided

### Opportunity 187

LVL@CMP:localize-reachability-failure//compare-probes/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · performance unknown · guidance guided

### Opportunity 188

CONCEPT@TOPIC:networking//loopback-address · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · performance unknown · guidance guided · knowledge explain

### Opportunity 189

CONCEPT@TOPIC:networking//published-port · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · performance unknown · guidance guided · knowledge explain

### Opportunity 190

PRIN@TOPIC:networking//loopback-only-publication · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · performance unknown · guidance guided · knowledge explain

### Opportunity 191

LVL@CMP:verify-deployment//compare-release/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · practise · performance unknown · guidance guided

### Opportunity 192

PRIN@TOPIC:networking//loopback-only-publication · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 193

LVL@CMP:localize-reachability-failure//verify-route/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · performance unknown · guidance guided

### Opportunity 194

TOOL@TOPIC:observability//openobserve · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · practise · practises · LVL@CMP:trace-behavior//read-view/basic · performance unknown · guidance guided

### Opportunity 195

LVL@CMP:trace-behavior//read-view/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · practise · performance unknown · guidance guided

### Opportunity 196

LVL@CMP:trace-behavior//correlate-response/basic · planned · [W4](../plans/plan/PLAN-04/README.md) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · practise · performance unknown · guidance guided

### Opportunity 197

CMP:verify-deployment · planned · [W4](../plans/plan/PLAN-04/README.md) · software-project · Sprint release · timing unknown · practise · performance apply · guidance unknown · Make the released increment accessible to the customer and TA · Agreed access method allowed.
One laptop check cannot establish continued availability. · [sprint release](../external.md#sprint-release)

### Opportunity 198

CONCEPT@TOPIC:access//authorization · planned · [W5](../plans/plan/PLAN-05/README.md) · lecture · PLAN-05/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 199

CMP:verify-access-rule · planned · [W5](../plans/plan/PLAN-05/README.md) · lecture · PLAN-05/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 200

CMP:trace-behavior · planned · [W5](../plans/plan/PLAN-05/README.md) · lecture · PLAN-05/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 201

CMP:locate-code · planned · [W5](../plans/plan/PLAN-05/README.md) · lecture · PLAN-05/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 202

TOOL@TOPIC:backend//python-debugger · planned · [W5](../plans/plan/PLAN-05/README.md) · lecture · PLAN-05/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 203

Match response ID to application event · planned · [W5](../plans/plan/PLAN-05/README.md) · lab · Week 5 boundary · timing week-end · practise · performance apply · guidance guided · Match the response to its event · Planned browser and documented API comparison with the same identity. · design/curriculum/scenarios.md#L20

### Opportunity 204

CMP:verify-deployment · planned · [W5](../plans/plan/PLAN-05/README.md) · software-project · 2026 customer access · timing unknown · practise · performance apply · guidance unknown · Provide customer and TA access to the increment · No owner-only poll rule specified. · [customer access](../external.md#customer-access)

### Opportunity 205

CMP:locate-code · planned · [W6](../plans/plan/PLAN-06/README.md) · lecture · PLAN-06/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 206

CMP:explain-transformation · planned · [W6](../plans/plan/PLAN-06/README.md) · lecture · PLAN-06/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 207

CMP:trace-behavior · planned · [W6](../plans/plan/PLAN-06/README.md) · lecture · PLAN-06/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 208

TOOL@TOPIC:backend//python-debugger · planned · [W6](../plans/plan/PLAN-06/README.md) · lecture · PLAN-06/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 209

CMP:trace-behavior · planned · [W6](../plans/plan/PLAN-06/README.md) · software-project · 2026 assignments · timing unknown · practise · performance explain · guidance unknown · Explain a multi-component request and its boundaries · SWP requires a sequence diagram.
Week 6 traces supplied code only. · [sequence diagrams](../external.md#sequence-diagrams)

### Opportunity 210

CMP:judge-compliance · planned · [W6](../plans/plan/PLAN-06/README.md) · software-project · 2026 assignments · timing unknown · practise · performance apply · guidance unknown · Verify maintenance acceptance criteria before merge · Keep affected tests current.
Running supplied checks samples only part of this work. · [maintenance](../external.md#maintenance)

### Opportunity 211

TOOL@TOPIC:database//pgadmin · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · PLAN-07/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 212

CONCEPT@TOPIC:database//composite-key · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//keys · activity keys · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 213

CONCEPT@TOPIC:database//composite-key · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//keys · activity keys · operation OP@PLAN-07//ACT:keys//match-voter-account · introduce · performance unknown · guidance unknown · Use polls 41 and 42 throughout the lecture.
Ask students to explain how the same rule applies to the lab polls.
Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment. · instructor demonstration

### Opportunity 214

CONCEPT@TOPIC:database//composite-key · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//identify · activity identify · practise · performance unknown · guidance guided

### Opportunity 215

CONCEPT@TOPIC:database//composite-key · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//identify · activity identify · operation OP@PLAN-07//ACT:identify//mark-affected-row · practise · performance unknown · guidance guided · Show two accounts with the same display name.
Ask for a reason before revealing the key. · knowledge explain, apply

### Opportunity 216

CONCEPT@TOPIC:database//current-state-and-event-history · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · practise · performance unknown · guidance guided

### Opportunity 217

PRIN@TOPIC:database//latest-accepted-update · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · practise · performance unknown · guidance guided

### Opportunity 218

CONCEPT@TOPIC:database//current-state-and-event-history · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · practise · performance unknown · guidance guided · Collect predictions before displaying the current view.
Ask what information would be missing without the order. · knowledge apply

### Opportunity 219

PRIN@TOPIC:database//latest-accepted-update · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · practise · performance unknown · guidance guided · Collect predictions before displaying the current view.
Ask what information would be missing without the order. · knowledge apply

### Opportunity 220

CMP:inspect-stored-state · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 221

TOOL@TOPIC:database//pgadmin · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//filter-choices · demonstrate · introduces · LVL@CMP:inspect-stored-state//query-pgadmin/basic · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change. · instructor demonstration

### Opportunity 222

LVL@CMP:inspect-stored-state//query-pgadmin/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//filter-choices · introduce · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change. · instructor demonstration

### Opportunity 223

LVL@CMP:inspect-stored-state//select-record/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//filter-choices · introduce · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change. · instructor demonstration

### Opportunity 224

TOOL@TOPIC:database//pgadmin · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//join-accounts · demonstrate · introduces · LVL@CMP:inspect-stored-state//query-pgadmin/basic · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change. · instructor demonstration

### Opportunity 225

LVL@CMP:inspect-stored-state//query-pgadmin/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//join-accounts · introduce · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change. · instructor demonstration

### Opportunity 226

TOOL@TOPIC:database//pgadmin · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//rerun-after-switch · demonstrate · introduces · LVL@CMP:inspect-stored-state//query-pgadmin/basic · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change. · instructor demonstration

### Opportunity 227

LVL@CMP:inspect-stored-state//query-pgadmin/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//rerun-after-switch · introduce · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change. · instructor demonstration

### Opportunity 228

LVL@CMP:inspect-stored-state//compare-rows/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//rerun-after-switch · introduce · performance unknown · guidance unknown · Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change. · instructor demonstration

### Opportunity 229

CMP:reconcile-metric · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//group · activity group · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 230

CONCEPT@TOPIC:database//current-state-and-event-history · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//group · activity group · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 231

PRIN@TOPIC:database//moving-preserves-total · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//group · activity group · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 232

TOOL@TOPIC:database//pgadmin · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//group · activity group · operation OP@PLAN-07//ACT:group//group-before-after · demonstrate · introduces · LVL@CMP:inspect-stored-state//query-pgadmin/basic · performance unknown · guidance unknown · Keep the contributing IDs visible beside the aggregate.
Ask which records would settle a dispute about an earlier vote. · instructor demonstration

### Opportunity 233

LVL@CMP:inspect-stored-state//query-pgadmin/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//group · activity group · operation OP@PLAN-07//ACT:group//group-before-after · introduce · performance unknown · guidance unknown · Keep the contributing IDs visible beside the aggregate.
Ask which records would settle a dispute about an earlier vote. · instructor demonstration

### Opportunity 234

LVL@CMP:reconcile-metric//match-population/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//group · activity group · operation OP@PLAN-07//ACT:group//group-before-after · introduce · performance unknown · guidance unknown · Keep the contributing IDs visible beside the aggregate.
Ask which records would settle a dispute about an earlier vote. · instructor demonstration

### Opportunity 235

CMP:diagnose-discrepancy · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · performance unknown · guidance guided

### Opportunity 236

CONCEPT@TOPIC:testing//test-oracle · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · performance unknown · guidance guided

### Opportunity 237

PRIN@TOPIC:database//moving-preserves-total · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · performance unknown · guidance guided

### Opportunity 238

PRIN@TOPIC:database//moving-preserves-total · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//predict-groups · practise · performance unknown · guidance guided · Ask pairs to name the next values to inspect if the total agrees.
Keep the post-assessment individual: no neighbour discussion before answers are committed. · knowledge apply

### Opportunity 239

CONCEPT@TOPIC:testing//test-oracle · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//predict-groups · practise · performance unknown · guidance guided · Ask pairs to name the next values to inspect if the total agrees.
Keep the post-assessment individual: no neighbour discussion before answers are committed. · knowledge apply

### Opportunity 240

LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//trace-divergence · practise · performance unknown · guidance guided · Ask pairs to name the next values to inspect if the total agrees.
Keep the post-assessment individual: no neighbour discussion before answers are committed.

### Opportunity 241

CONCEPT@TOPIC:testing//test-oracle · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · practise · performance unknown · guidance independent · Ask pairs to name the next values to inspect if the total agrees.
Keep the post-assessment individual: no neighbour discussion before answers are committed. · knowledge apply · changed case

### Opportunity 242

LVL@CMP:evaluate-check//find-escape/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · practise · performance unknown · guidance independent · Ask pairs to name the next values to inspect if the total agrees.
Keep the post-assessment individual: no neighbour discussion before answers are committed. · changed case

### Opportunity 243

LVL@CMP:run-known-revision//check-fixture/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · practise · performance unknown · guidance guided

### Opportunity 244

LVL@CMP:trace-behavior//match-response/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · practise · performance unknown · guidance guided

### Opportunity 245

PRIN@TOPIC:database//latest-accepted-update · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · practise · performance unknown · guidance independent · knowledge apply

### Opportunity 246

TOOL@TOPIC:database//psql · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · practise · practises · LVL@CMP:inspect-stored-state//query-psql/intermediate · performance unknown · guidance independent · changed case

### Opportunity 247

LVL@CMP:inspect-stored-state//query-psql/intermediate · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · practise · performance unknown · guidance independent · changed case

### Opportunity 248

TOOL@TOPIC:database//psql · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · practise · practises · LVL@CMP:inspect-stored-state//query-psql/basic · performance unknown · guidance independent

### Opportunity 249

LVL@CMP:inspect-stored-state//query-psql/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · practise · performance unknown · guidance independent

### Opportunity 250

LVL@CMP:inspect-stored-state//compare-rows/intermediate · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · practise · performance unknown · guidance independent

### Opportunity 251

TOOL@TOPIC:database//psql · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · practises · LVL@CMP:inspect-stored-state//query-psql/basic · performance unknown · guidance guided

### Opportunity 252

LVL@CMP:inspect-stored-state//query-psql/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · performance unknown · guidance guided

### Opportunity 253

LVL@CMP:inspect-stored-state//compare-rows/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · performance unknown · guidance guided

### Opportunity 254

LVL@CMP:trace-behavior//match-events/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//match-request-id · practise · performance unknown · guidance guided

### Opportunity 255

LVL@CMP:locate-code//find-handler/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//trace-handler-write · practise · performance unknown · guidance guided

### Opportunity 256

LVL@CMP:locate-code//follow-calls/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//follow-results-handler · practise · performance unknown · guidance guided

### Opportunity 257

LVL@CMP:reconcile-metric//recompute-metric/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//compare-displayed-counts · practise · performance unknown · guidance guided

### Opportunity 258

LVL@CMP:diagnose-discrepancy//compare-causes/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//predict · exercise EX-03 · activity predict · operation OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · practise · performance unknown · guidance independent

### Opportunity 259

TOOL@TOPIC:database//psql · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · practise · practises · LVL@CMP:inspect-stored-state//query-psql/basic · performance unknown · guidance guided

### Opportunity 260

LVL@CMP:inspect-stored-state//query-psql/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · practise · performance unknown · guidance guided

### Opportunity 261

LVL@CMP:reconcile-metric//match-population/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · practise · performance unknown · guidance guided

### Opportunity 262

LVL@CMP:reconcile-metric//recompute-metric/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts · practise · performance unknown · guidance guided

### Opportunity 263

LVL@CMP:trace-behavior//compare-trace/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · practise · performance unknown · guidance guided

### Opportunity 264

LVL@CMP:reconcile-metric//recompute-metric/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · practise · performance unknown · guidance guided

### Opportunity 265

LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · practise · performance unknown · guidance guided

### Opportunity 266

LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · practise · performance unknown · guidance guided

### Opportunity 267

CONCEPT@TOPIC:testing//test-oracle · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · practise · performance unknown · guidance guided · knowledge apply

### Opportunity 268

LVL@CMP:evaluate-repairs//predict-patches/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · practise · performance unknown · guidance guided

### Opportunity 269

LVL@CMP:evaluate-repairs//compare-runs/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//run-both-functions · practise · performance unknown · guidance guided

### Opportunity 270

LVL@CMP:evaluate-repairs//judge-criteria/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · performance unknown · guidance guided

### Opportunity 271

LVL@CMP:judge-compliance//judge-observations/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · performance unknown · guidance guided

### Opportunity 272

LVL@CMP:evaluate-check//strengthen-check/basic · planned · [W7](../plans/plan/PLAN-07/README.md) · lab · ACT@LAB-07//EX-04//vary · exercise EX-04 · activity vary · operation OP@LAB-07//EX-04//ACT:vary//predict-partner-output · practise · performance unknown · guidance guided

### Opportunity 273

CMP:judge-compliance · planned · [W7](../plans/plan/PLAN-07/README.md) · software-project · 2026 verification · timing unknown · practise · performance apply · guidance unknown · Verify acceptance criteria before merge · Maintain affected tests.
The local exercise compares functions only. · [merge checks](../external.md#merge-checks)

### Opportunity 274

CONCEPT@TOPIC:testing//test-oracle · planned · [W8](../plans/plan/PLAN-08/README.md) · lecture · PLAN-08/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 275

CONCEPT@TOPIC:testing//measurement-boundary · planned · [W8](../plans/plan/PLAN-08/README.md) · lecture · PLAN-08/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 276

CMP:evaluate-check · planned · [W8](../plans/plan/PLAN-08/README.md) · lecture · PLAN-08/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 277

CMP:interpret-ci-run · planned · [W8](../plans/plan/PLAN-08/README.md) · lecture · PLAN-08/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 278

TOOL@TOPIC:testing//pytest · planned · [W8](../plans/plan/PLAN-08/README.md) · lecture · PLAN-08/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 279

CMP:interpret-ci-run · planned · [W8](../plans/plan/PLAN-08/README.md) · software-project · 2026 release acceptance · timing unknown · practise · performance apply · guidance unknown · Verify protected-branch CI evidence · Run links, reports and documented exceptions required. · [continuous integration](../external.md#continuous-integration)

### Opportunity 280

CMP:judge-compliance · planned · [W8](../plans/plan/PLAN-08/README.md) · software-project · 2026 release acceptance · timing unknown · practise · performance apply · guidance unknown · Document customer acceptance runs · Three active scenarios.
One browser replay samples only a single journey. · [acceptance testing](../external.md#acceptance-testing)

### Opportunity 281

CONCEPT@TOPIC:testing//measurement-boundary · planned · [W9](../plans/plan/PLAN-09/README.md) · lecture · PLAN-09/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 282

CMP:reconcile-metric · planned · [W9](../plans/plan/PLAN-09/README.md) · lecture · PLAN-09/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 283

CMP:trace-behavior · planned · [W9](../plans/plan/PLAN-09/README.md) · lecture · PLAN-09/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 284

TOOL@TOPIC:observability//openobserve · planned · [W9](../plans/plan/PLAN-09/README.md) · lecture · PLAN-09/lecture · demonstrate · performance unknown · guidance unknown

### Opportunity 285

CMP:communicate-evidence · planned · [W9](../plans/plan/PLAN-09/README.md) · software-project · Customer trial · timing unknown · practise · performance apply · guidance unknown · Record customer use and turn reported problems into traceable actions · Historical trial expectation.
Telemetry can support follow-up without establishing the customer's experience. · [customer trial](../external.md#customer-trial)

### Opportunity 286

CMP:reproduce-discrepancy · planned · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 287

CMP:diagnose-discrepancy · planned · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 288

CMP:evaluate-repairs · planned · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 289

CMP:judge-compliance · planned · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 290

CMP:evaluate-check · planned · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 291

CMP:communicate-evidence · planned · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 292

PRIN@TOPIC:database//latest-accepted-update · planned · [W10](../plans/plan/PLAN-10/README.md) · lecture · PLAN-10/lecture · introduce · performance unknown · guidance unknown · form unspecified

### Opportunity 293

CMP:communicate-evidence · planned · [W10](../plans/plan/PLAN-10/README.md) · software-project · 2026 bug report · timing unknown · practise · performance apply · guidance unknown · Document reproducible steps, environment, expected and actual behavior and fix criteria · Template requirement.
No prior proficiency inferred. · [bug reports](../external.md#bug-reports)

### Opportunity 294

CMP:communicate-evidence · planned · [W11](../plans/plan/PLAN-11/README.md) · software-project · 2026 customer handover · timing unknown · practise · performance explain · guidance unknown · Communicate troubleshooting guidance and known limitations · Historical customer-facing documentation requirement.
Oral reasoning samples only part of this work. · [customer handover](../external.md#customer-handover)
