<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-*/plan.ncl, design/curriculum/competencies.ncl, design/competencies/cmp/*.ncl, wiki/wiki.ncl or their imports instead.
Regenerate with render_tools.py.
-->

# Planned tool exposure

A dash means reviewed and empty.
A question mark marks incomplete records.
First recorded lists the earliest evidence available, even when earlier weeks are unknown.
New interfaces counts distinct first exposures only when earlier coverage is complete.
Reuse requires a positive record in an earlier week.
Each level contributes every tool it declares.
Legacy client bindings still appear for levels with empty lists.
Week 1 Docker practice is conditional on installation.
A shell lookup failure gives no Docker evidence.
Individual practical checks sample students.
They do not establish use by everyone.

## Weekly summary

| Week                                 | New interfaces | First recorded                                           | Reused                                      | Mentioned                                                                         | Demonstrated                                                                      | Practised                                           | Assumed            | Quiz | Individual practical |
| ------------------------------------ | -------------- | -------------------------------------------------------- | ------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------- | ------------------ | ---- | -------------------- |
| [1](../plans/plan/PLAN-01/plan.ncl)  | 5              | Docker, Git, Nix, Python interpreter, Terminal and shell | —                                           | —                                                                                 | Git, Nix, Python interpreter, Terminal and shell                                  | Docker, Nix, Python interpreter, Terminal and shell | Terminal and shell | —    | —                    |
| [2](../plans/plan/PLAN-02/plan.ncl)  | 4              | Browser, GitHub, GitHub Actions, SSH                     | Git, Python interpreter, Terminal and shell | Browser, Git, GitHub, GitHub Actions, Python interpreter, SSH, Terminal and shell | Browser, Git, GitHub, GitHub Actions, Python interpreter, SSH, Terminal and shell | Browser, GitHub, GitHub Actions                     | —                  | —    | —                    |
| [3](../plans/plan/PLAN-03/plan.ncl)  | 1              | Docker Compose                                           | Docker                                      | —                                                                                 | —                                                                                 | Docker, Docker Compose                              | —                  | —    | —                    |
| [4](../plans/plan/PLAN-04/plan.ncl)  | 2 + ?          | OpenObserve, curl, ?                                     | Docker Compose, Git, SSH, ?                 | Docker Compose, Git, OpenObserve, SSH, curl, ?                                    | ?                                                                                 | OpenObserve                                         | —                  | —    | —                    |
| [5](../plans/plan/PLAN-05/plan.ncl)  | ?              | Browser DevTools, Python debugger, ?                     | Browser, OpenObserve, ?                     | Browser, Browser DevTools, OpenObserve                                            | Python debugger                                                                   | ?                                                   | ?                  | —    | ?                    |
| [6](../plans/plan/PLAN-06/plan.ncl)  | ?              | FastAPI, ?                                               | Python debugger, ?                          | FastAPI                                                                           | Python debugger                                                                   | ?                                                   | ?                  | —    | ?                    |
| [7](../plans/plan/PLAN-07/plan.ncl)  | ?              | pgAdmin, psql                                            | ?                                           | —                                                                                 | pgAdmin                                                                           | psql                                                | —                  | —    | —                    |
| [8](../plans/plan/PLAN-08/plan.ncl)  | ?              | pytest, ?                                                | GitHub Actions, ?                           | GitHub Actions                                                                    | pytest                                                                            | ?                                                   | ?                  | —    | ?                    |
| [9](../plans/plan/PLAN-09/plan.ncl)  | ?              | ?                                                        | Browser, OpenObserve, ?                     | Browser                                                                           | OpenObserve                                                                       | ?                                                   | ?                  | —    | ?                    |
| [10](../plans/plan/PLAN-10/plan.ncl) | ?              | ?                                                        | Docker Compose, Git, OpenObserve, psql, ?   | Docker Compose, Git, OpenObserve, psql                                            | —                                                                                 | ?                                                   | ?                  | —    | ?                    |
| [11](../plans/plan/PLAN-11/plan.ncl) | ?              | ?                                                        | ?                                           | ?                                                                                 | ?                                                                                 | ?                                                   | ?                  | ?    | ?                    |

## Environment

This legacy inventory shows only explicit selections.
Weeks 1, 3 and 7 now use level declarations, so their environment inventories are unknown here.
A service or wrapper may already be supplied.
Private quiz solutions are excluded.
Lecture summaries record exposure only.
Environment use alone earns no learning credit.

| Week | Staff                                                                             | Students                                                                          | Practical checks                                                                  | Optional |
| ---- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | -------- |
| 1    | ?                                                                                 | ?                                                                                 | ?                                                                                 | —        |
| 2    | Browser, Git, GitHub, GitHub Actions, Python interpreter, SSH, Terminal and shell | Browser, Git, GitHub, GitHub Actions, Python interpreter, SSH, Terminal and shell | Browser, Git, GitHub, GitHub Actions, Python interpreter, SSH, Terminal and shell | —        |
| 3    | ?                                                                                 | ?                                                                                 | ?                                                                                 | —        |
| 4    | —                                                                                 | Docker Compose, Git, OpenObserve, SSH, curl                                       | Docker Compose, Git, OpenObserve, SSH, curl                                       | —        |
| 5    | —                                                                                 | ?                                                                                 | ?                                                                                 | —        |
| 6    | —                                                                                 | ?                                                                                 | ?                                                                                 | —        |
| 7    | ?                                                                                 | ?                                                                                 | ?                                                                                 | —        |
| 8    | —                                                                                 | ?                                                                                 | ?                                                                                 | —        |
| 9    | —                                                                                 | ?                                                                                 | ?                                                                                 | —        |
| 10   | —                                                                                 | ?                                                                                 | ?                                                                                 | —        |
| 11   | —                                                                                 | ?                                                                                 | ?                                                                                 | —        |

## Practice checks, alternatives and tool-free evidence

Practice checks do not count as individual samples.
Tool-free levels require no interface.
A legacy choice requires one client.
Saved or supplied evidence requires no client for that performance.

- [W1 · predict-latest-choice](../../lectures/lecture-01/session.ncl#L29) — OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · Model the latest-choice rule with two votes by one voter. · Demonstrated · introduces LVL@CMP:explain-transformation//predict-values/basic · tool-free
- [W1 · dict-prediction](../../lectures/lecture-01/session.ncl#L60) — OP@PLAN-01//ACT:dict-prediction//dict-prediction · Trace a switch from B to A on paper. · Practised · guided · practises LVL@CMP:explain-transformation//predict-values/basic · tool-free
- [W1 · shell-versus-host](../../lectures/lecture-01/session.ncl#L91) — OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · Compare command lookup before and after activation and capture a missing script. · Demonstrated · introduces LVL@CMP:run-known-revision//interpret-run/basic · tool-free
- [W1 · fresh-checkout](../../lectures/lecture-01/session.ncl#L112) — OP@PLAN-01//ACT:fresh-checkout//verify-source · Compare the checkout path and SHA with the release, then show the staged tally change and excluded logs. · Demonstrated · introduces LVL@CMP:run-known-revision//identify-checkout/basic · tool-free
- [W1 · fresh-checkout](../../lectures/lecture-01/session.ncl#L112) — OP@PLAN-01//ACT:fresh-checkout//verify-source · Compare the checkout path and SHA with the release, then show the staged tally change and excluded logs. · Demonstrated · introduces LVL@CMP:prepare-change//review-diff/basic · tool-free
- [W1 · fresh-checkout](../../lectures/lecture-01/session.ncl#L112) — OP@PLAN-01//ACT:fresh-checkout//fresh-checkout · Demonstrate the clean switch and contrast the changed result with the missing file. · Demonstrated · introduces LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · Practised · guided · practises LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · Practised · guided · practises LVL@CMP:run-known-revision//identify-checkout/basic · tool-free
- [W1 · ACT@LAB-01//EX-01//recover](../plans/plan/PLAN-01/README.md#operations-and-tools) — OP@LAB-01//EX-01//ACT:recover//recover · Repeat activation in a fresh terminal and record any recovery steps. · Practised · guided · practises LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · CHECK@LAB-01//EX-01//restart](../plans/plan/PLAN-01/README.md#assessment-coverage) — OP@LAB-01//EX-01//CHECK:restart//show · Practice check · Proposed, guided · assesses LVL@CMP:run-known-revision//verify-runtime/basic · level · Terminal and shell
- [W1 · CHECK@LAB-01//EX-01//restart](../plans/plan/PLAN-01/README.md#assessment-coverage) — OP@LAB-01//EX-01//CHECK:restart//show · Practice check · Proposed, guided · assesses LVL@CMP:run-known-revision//verify-runtime/basic · level · Python interpreter
- [W1 · CHECK@LAB-01//EX-01//restart](../plans/plan/PLAN-01/README.md#assessment-coverage) — OP@LAB-01//EX-01//CHECK:restart//show · Practice check · Proposed, guided · assesses LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · ACT@LAB-01//EX-02//trace](../plans/plan/PLAN-01/README.md#operations-and-tools) — OP@LAB-01//EX-02//ACT:trace//trace · Predict both writes to Ana’s key and compare the first and switch runs. · Practised · guided · practises LVL@CMP:explain-transformation//predict-values/basic · tool-free
- [W1 · CHECK@LAB-01//EX-02//overwrite](../plans/plan/PLAN-01/README.md#assessment-coverage) — OP@LAB-01//EX-02//CHECK:overwrite//show · Practice check · Proposed, guided · assesses LVL@CMP:explain-transformation//predict-values/basic · tool-free
- [W1 · ACT@LAB-01//EX-03//capture](../plans/plan/PLAN-01/README.md#operations-and-tools) — OP@LAB-01//EX-03//ACT:capture//capture · Capture a working switch and a missing script with separate streams and status. · Practised · guided · practises LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · ACT@LAB-01//EX-03//compare](../plans/plan/PLAN-01/README.md#operations-and-tools) — OP@LAB-01//EX-03//ACT:compare//compare · Review the staged change, compare both cases and reverse the patch. · Practised · guided · practises LVL@CMP:run-known-revision//interpret-run/basic · tool-free
- [W1 · ACT@LAB-01//EX-03//compare](../plans/plan/PLAN-01/README.md#operations-and-tools) — OP@LAB-01//EX-03//ACT:compare//compare · Review the staged change, compare both cases and reverse the patch. · Practised · guided · practises LVL@CMP:prepare-change//review-diff/basic · tool-free
- [W1 · CHECK@LAB-01//EX-03//classify](../plans/plan/PLAN-01/README.md#assessment-coverage) — OP@LAB-01//EX-03//CHECK:classify//show · Practice check · Proposed, guided · assesses LVL@CMP:run-known-revision//interpret-run/basic · tool-free
- [W3 · isolate](../../lectures/lecture-03/session.ncl#L26) — OP@PLAN-03//ACT:isolate//mark-stalled-service · Mark the stalled service and compare the database ID and start time across the timeout. · Demonstrated · introduces LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · layers](../../lectures/lecture-03/session.ncl#L46) — OP@PLAN-03//ACT:layers//trace-writes · Match each write path to its mount destination and name the source, or identify the writable layer. · Demonstrated · introduces LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · predict-storage](../../lectures/lecture-03/session.ncl#L75) — OP@PLAN-03//ACT:predict-storage//locate-writes · Locate each write on the storage diagram. · Assumed · requires LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-01//baseline](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · Start the services, inspect their IDs and database uptime and look up Ada’s choice. · Practised · guided · practises LVL@CMP:recover-service//capture-baseline/basic · tool-free
- [W3 · CHECK@LAB-03//EX-01//baseline](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-01//CHECK:baseline//show · Practice check · Proposed, guided · assesses LVL@CMP:recover-service//capture-baseline/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//record-baseline · Record both container IDs and uptimes and look up Ada in poll 31. · Practised · guided · practises LVL@CMP:recover-service//capture-baseline/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//restart-hung-app · Inspect the project and logs and restart only the hung application. · Practised · guided · practises LVL@CMP:recover-service//isolate-restart/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//retry-and-verify · Retry the save, look up the original vote and compare database identity and uptime. · Practised · guided · practises LVL@CMP:recover-service//retry-save/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//retry-and-verify · Retry the save, look up the original vote and compare database identity and uptime. · Practised · guided · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//retry-and-verify · Retry the save, look up the original vote and compare database identity and uptime. · Practised · guided · practises LVL@CMP:recover-service//verify-recovery/basic · tool-free
- [W3 · CHECK@LAB-03//EX-02//recovery-demo](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-02//CHECK:recovery-demo//retry · Individual practical · Proposed, guided · assesses LVL@CMP:recover-service//retry-save/basic · tool-free
- [W3 · CHECK@LAB-03//EX-02//recovery-demo](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services · Individual practical · Proposed, guided · assesses LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · CHECK@LAB-03//EX-02//recovery-demo](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services · Individual practical · Proposed, guided · assesses LVL@CMP:recover-service//verify-recovery/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//restart-postgresql · Restart only PostgreSQL.
  After readiness, compare IDs and uptimes and look up Ada in poll 31. · Practised · guided · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//restart-postgresql · Restart only PostgreSQL.
  After readiness, compare IDs and uptimes and look up Ada in poll 31. · Practised · guided · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//replace-postgresql · Replace only PostgreSQL.
  After readiness, compare IDs and uptimes and repeat the lookup. · Practised · guided · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//replace-postgresql · Replace only PostgreSQL.
  After readiness, compare IDs and uptimes and repeat the lookup. · Practised · guided · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//compare-mount · Compare the live mount destinations with the data directory and match the new container to its image and startup log. · Practised · guided · practises LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//compare-mount · Compare the live mount destinations with the data directory and match the new container to its image and startup log. · Practised · guided · practises LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W3 · CHECK@LAB-03//EX-03//storage](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-03//CHECK:storage//show · Practice check · Proposed, guided · assesses LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · CHECK@LAB-03//EX-03//storage](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-03//CHECK:storage//show · Practice check · Proposed, guided · assesses LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · CHECK@LAB-03//EX-03//storage](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-03//CHECK:storage//show · Practice check · Proposed, guided · assesses LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · Recreate only PostgreSQL, inspect the live mount and look up Ada in poll 31 after readiness. · Practised · guided · practises LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · Recreate only PostgreSQL, inspect the live mount and look up Ada in poll 31 after readiness. · Practised · guided · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally.
  Replace PostgreSQL with records, then spare, then records again.
  Check the mount and vote after each replacement. · Practised · guided · practises LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally.
  Replace PostgreSQL with records, then spare, then records again.
  Check the mount and vote after each replacement. · Practised · guided · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally.
  Replace PostgreSQL with records, then spare, then records again.
  Check the mount and vote after each replacement. · Practised · guided · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. · Practised · guided · practises LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. · Practised · guided · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. · Practised · guided · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W3 · CHECK@LAB-03//EX-04//mount-demo](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · Individual practical · Proposed, guided · assesses LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · CHECK@LAB-03//EX-04//mount-demo](../plans/plan/PLAN-03/README.md#assessment-coverage) — OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · Individual practical · Proposed, guided · assesses LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W7 · lookup](../../lectures/lecture-07/session.ncl#L87) — OP@PLAN-07//ACT:lookup//filter-choices · Identify the two key columns and filter the choices by poll and voter. · Demonstrated · introduces LVL@CMP:inspect-stored-state//select-record/basic · tool-free
- [W7 · lookup](../../lectures/lecture-07/session.ncl#L87) — OP@PLAN-07//ACT:lookup//rerun-after-switch · After voter 8 switches to A in poll 41, rerun the lookup in a separate session. · Demonstrated · introduces LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W7 · group](../../lectures/lecture-07/session.ncl#L117) — OP@PLAN-07//ACT:group//group-before-after · Group choices before and after filtering to poll 41. · Demonstrated · introduces LVL@CMP:reconcile-metric//match-population/basic · tool-free
- [W7 · forecast-counts](../../lectures/lecture-07/session.ncl#L132) — OP@PLAN-07//ACT:forecast-counts//trace-divergence · Trace stored choices through tally input and output to the API response. · Practised · guided · practises LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W7 · forecast-counts](../../lectures/lecture-07/session.ncl#L132) — OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · Judge the switch-back case alone against total-only and per-choice oracles. · Practised · independent · practises LVL@CMP:evaluate-check//find-escape/basic · tool-free
- [W7 · ACT@LAB-07//EX-01//start](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-01//ACT:start//reload-and-match · Reload as Mira, check both polls and match the response ID to the logged request and revision. · Practised · guided · practises LVL@CMP:run-known-revision//check-fixture/basic · tool-free
- [W7 · ACT@LAB-07//EX-01//start](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-01//ACT:start//reload-and-match · Reload as Mira, check both polls and match the response ID to the logged request and revision. · Practised · guided · practises LVL@CMP:trace-behavior//match-response/basic · tool-free
- [W7 · CHECK@LAB-07//EX-01//baseline-check](../plans/plan/PLAN-07/README.md#assessment-coverage) — OP@LAB-07//EX-01//CHECK:baseline-check//show-polls · Practice check · Proposed, guided · assesses LVL@CMP:run-known-revision//check-fixture/basic · tool-free
- [W7 · CHECK@LAB-07//EX-01//baseline-check](../plans/plan/PLAN-07/README.md#assessment-coverage) — OP@LAB-07//EX-01//CHECK:baseline-check//match-request · Practice check · Proposed, guided · assesses LVL@CMP:trace-behavior//match-response/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · Repeat the lookup in psql and compare the rows using the poll and voter filters you chose. · Practised · independent · practises LVL@CMP:inspect-stored-state//compare-rows/intermediate · tool-free
- [W7 · ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:inspect//locate-handler · Locate the vote handler in source. · Assumed · requires LVL@CMP:locate-code//find-handler/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//join](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:join//join-accounts · Join the choices to accounts and compare with the saved rows from before the switch. · Practised · guided · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//join](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:join//match-request-id · Match the vote response’s X-Request-ID to the server event. · Practised · guided · practises LVL@CMP:trace-behavior//match-events/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//join](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:join//trace-handler-write · Trace the event to the write in the handler. · Practised · guided · practises LVL@CMP:locate-code//find-handler/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//page](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:page//follow-results-handler · Follow the results handler to the poll filter and tally. · Practised · guided · practises LVL@CMP:locate-code//follow-calls/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//page](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:page//compare-displayed-counts · Refresh poll 17, identify the response that supplied the displayed counts and compare both sets of counts with the prediction. · Practised · guided · practises LVL@CMP:reconcile-metric//recompute-metric/basic · tool-free
- [W7 · CHECK@LAB-07//EX-02//filter-demo](../plans/plan/PLAN-07/README.md#assessment-coverage) — OP@LAB-07//EX-02//CHECK:filter-demo//match-switch · Individual practical · Agreed, guided · assesses LVL@CMP:trace-behavior//match-events/basic · tool-free
- [W7 · CHECK@LAB-07//EX-02//filter-demo](../plans/plan/PLAN-07/README.md#assessment-coverage) — OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices · Individual practical · Agreed, guided · assesses LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//predict](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · Predict Ana’s stored choice under each explanation. · Practised · independent · practises LVL@CMP:diagnose-discrepancy//compare-causes/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//compare](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · Group the choices with and without the poll filter. · Practised · guided · practises LVL@CMP:reconcile-metric//match-population/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//compare](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts · Predict both faulty counts and the working tally before running the script. · Practised · guided · practises LVL@CMP:reconcile-metric//recompute-metric/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//compare](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · Record the inputs and counts for the change, candidate A and the restored baseline. · Practised · guided · practises LVL@CMP:trace-behavior//compare-trace/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//explain](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · Compare the two recorded tallies for poll 17 with the SQL rows. · Practised · guided · practises LVL@CMP:reconcile-metric//recompute-metric/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//explain](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · Compare the two recorded tallies for poll 17 with the SQL rows. · Practised · guided · practises LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//explain](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · Refresh as Ana and compare the live results response with the replay. · Practised · guided · practises LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · tool-free
- [W7 · CHECK@LAB-07//EX-03//replay-demo](../plans/plan/PLAN-07/README.md#assessment-coverage) — OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs · Individual practical · Proposed, guided · assesses LVL@CMP:reconcile-metric//match-population/basic · tool-free
- [W7 · CHECK@LAB-07//EX-03//replay-demo](../plans/plan/PLAN-07/README.md#assessment-coverage) — OP@LAB-07//EX-03//CHECK:replay-demo//compare-tallies · Individual practical · Proposed, guided · assesses LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//choose](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · Choose a pair and predict the required counts and both candidates’ outputs. · Practised · guided · practises LVL@CMP:evaluate-repairs//predict-patches/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//judge](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:judge//run-both-functions · Run both functions on identical inputs and compare totals and per-choice counts. · Practised · guided · practises LVL@CMP:evaluate-repairs//compare-runs/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//judge](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · Give a verdict for each function and rerun the chosen function on both cases. · Practised · guided · practises LVL@CMP:evaluate-repairs//judge-criteria/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//judge](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · Give a verdict for each function and rerun the chosen function on both cases. · Practised · guided · practises LVL@CMP:judge-compliance//judge-observations/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//vary](../plans/plan/PLAN-07/README.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:vary//predict-partner-output · Predict their outputs for the partner’s input and run the revised check. · Practised · guided · practises LVL@CMP:evaluate-check//strengthen-check/basic · tool-free
- [W7 · CHECK@LAB-07//EX-04//repeat-demo](../plans/plan/PLAN-07/README.md#assessment-coverage) — OP@LAB-07//EX-04//CHECK:repeat-demo//compare-candidates · Individual practical · Agreed, guided · assesses LVL@CMP:evaluate-check//find-escape/basic · tool-free
- [W7 · CHECK@LAB-07//EX-04//claim](../plans/plan/PLAN-07/README.md#assessment-coverage) — OP@LAB-07//EX-04//CHECK:claim//bound-claim · Practice check · Proposed, unknown · assesses LVL@CMP:evaluate-check//find-escape/basic · tool-free

## Selections and prerequisites

Warnings look for earlier practice with the same interface and exact level.
Quiz selections are private.
Exercise questions follow the final operation in their exercise.
Quizzes take place before the week’s activities.

No warnings.

## Tool matrix

One recorded week means a single known appearance.
Further uses may be missing.

| Tool                                                              | First recorded                 | Later weeks                                                                | Recorded weeks |
| ----------------------------------------------------------------- | ------------------------------ | -------------------------------------------------------------------------- | -------------- |
| [FastAPI](../../wiki/backend.md#fastapi)                          | [W6](#tool-fastapi)            | ?                                                                          | 1              |
| [Python debugger](../../wiki/backend.md#python-debugger)          | [W5](#tool-python-debugger)    | [W6](#tool-python-debugger)                                                | 2              |
| [Swagger UI](../../wiki/backend.md#swagger-ui)                    | ?                              | ?                                                                          | 0              |
| [Browser](../../wiki/browser.md#browser)                          | [W2](#tool-browser)            | [W5](#tool-browser), [W9](#tool-browser)                                   | 3              |
| [Browser DevTools](../../wiki/browser.md#browser-devtools)        | [W5](#tool-browser-devtools)   | ?                                                                          | 1              |
| [Docker](../../wiki/containers/storage.md#docker)                 | [W1](#tool-docker)             | [W3](#tool-docker)                                                         | 2              |
| [Docker Compose](../../wiki/containers/storage.md#docker-compose) | [W3](#tool-docker-compose)     | [W4](#tool-docker-compose), [W10](#tool-docker-compose)                    | 3              |
| [pgAdmin](../../wiki/database.md#pgadmin)                         | [W7](#tool-pgadmin)            | ?                                                                          | 1              |
| [PostgreSQL](../../wiki/database.md#postgresql)                   | ?                              | ?                                                                          | 0              |
| [psql](../../wiki/database.md#psql)                               | [W7](#tool-psql)               | [W10](#tool-psql)                                                          | 2              |
| [direnv](../../wiki/devshell.md#direnv)                           | ?                              | ?                                                                          | 0              |
| [GitLens](../../wiki/devshell.md#gitlens)                         | ?                              | ?                                                                          | 0              |
| [Nickel](../../wiki/devshell.md#nickel)                           | ?                              | ?                                                                          | 0              |
| [Nix](../../wiki/devshell.md#nix)                                 | [W1](#tool-nix)                | ?                                                                          | 1              |
| [pnpm](../../wiki/devshell.md#pnpm)                               | ?                              | ?                                                                          | 0              |
| [VS Code](../../wiki/devshell.md#vs-code)                         | ?                              | ?                                                                          | 0              |
| [Git](../../wiki/integration.md#git)                              | [W1](#tool-git)                | [W2](#tool-git), [W4](#tool-git), [W10](#tool-git)                         | 4              |
| [GitHub](../../wiki/integration.md#github)                        | [W2](#tool-github)             | ?                                                                          | 1              |
| [GitHub Actions](../../wiki/integration.md#github-actions)        | [W2](#tool-github-actions)     | [W8](#tool-github-actions)                                                 | 2              |
| [Course script (./lab)](../../wiki/integration.md#lab-script)     | ?                              | ?                                                                          | 0              |
| [curl](../../wiki/networking.md#curl)                             | [W4](#tool-curl)               | ?                                                                          | 1              |
| [OpenObserve](../../wiki/observability.md#openobserve)            | [W4](#tool-openobserve)        | [W5](#tool-openobserve), [W9](#tool-openobserve), [W10](#tool-openobserve) | 4              |
| [Poe the Poet (poe)](../../wiki/python.md#poe)                    | ?                              | ?                                                                          | 0              |
| [Pyright](../../wiki/python.md#pyright)                           | ?                              | ?                                                                          | 0              |
| [Python interpreter](../../wiki/python.md#python-interpreter)     | [W1](#tool-python-interpreter) | [W2](#tool-python-interpreter)                                             | 2              |
| [Ruff](../../wiki/python.md#ruff)                                 | ?                              | ?                                                                          | 0              |
| [ty](../../wiki/python.md#ty)                                     | ?                              | ?                                                                          | 0              |
| [uv](../../wiki/python.md#uv)                                     | ?                              | ?                                                                          | 0              |
| [jq](../../wiki/shell.md#jq)                                      | ?                              | ?                                                                          | 0              |
| [ripgrep](../../wiki/shell.md#ripgrep)                            | ?                              | ?                                                                          | 0              |
| [Terminal and shell](../../wiki/shell.md#terminal-and-shell)      | [W1](#tool-terminal-and-shell) | [W2](#tool-terminal-and-shell)                                             | 2              |
| [SSH](../../wiki/ssh.md#ssh)                                      | [W2](#tool-ssh)                | [W4](#tool-ssh)                                                            | 2              |
| [Playwright](../../wiki/testing.md#playwright)                    | ?                              | ?                                                                          | 0              |
| [pytest](../../wiki/testing.md#pytest)                            | [W8](#tool-pytest)             | ?                                                                          | 1              |

## Evidence

<a id="tool-fastapi"></a>

### FastAPI

- [W6 · lecture](../plans/plan/PLAN-06/plan.ncl#L19) — Mentioned

<a id="tool-python-debugger"></a>

### Python debugger

- [W5 · lecture](../plans/plan/PLAN-05/plan.ncl#L36) — Demonstrated
- [W6 · lecture](../plans/plan/PLAN-06/plan.ncl#L19) — Demonstrated

<a id="tool-browser"></a>

### Browser

- [W2 · lecture](../plans/plan/PLAN-02/plan.ncl#L38) — Demonstrated
- [W2 · trace-link](../../lectures/lecture-02/session.ncl#L59) — Demonstrated · OP@PLAN-02//ACT:trace-link//trace-link · Follow both labels and compare returned IDs with Ana’s latest choice. · · introduces LVL@CMP:trace-behavior//compare-trace/basic · example
- [W2 · prepare-change](../../lectures/lecture-02/session.ncl#L85) — Mentioned · OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs.
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L113) — Demonstrated · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement. · · introduces LVL@CMP:verify-deployment//match-build/basic · example
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L113) — Demonstrated · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement. · · introduces LVL@CMP:verify-deployment//replay-endpoint/basic · example
- [W2 · ACT@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. · guided
- [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-02//ACT:trace//trace · Trace Ana’s overwrite and compare both responses with the parent and the supplied diff. · guided
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-03//ACT:review//review · Apply the reverse patch, test both links, review in pairs and match each push log to its commit. · guided
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/README.md#operations-and-tools) — Practised · OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. · guided · practises LVL@CMP:verify-deployment//match-build/basic · example
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/README.md#operations-and-tools) — Practised · OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. · guided · practises LVL@CMP:verify-deployment//replay-endpoint/basic · example
- [W5 · lecture](../plans/plan/PLAN-05/plan.ncl#L36) — Mentioned
- [W9 · lecture](../plans/plan/PLAN-09/plan.ncl#L23) — Mentioned

<a id="tool-browser-devtools"></a>

### Browser DevTools

- [W5 · lecture](../plans/plan/PLAN-05/plan.ncl#L36) — Mentioned

<a id="tool-docker"></a>

### Docker

- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//docker-version · Only if Docker is installed, run docker version and check the Client and Server sections. · guided · practises LVL@CMP:run-known-revision//read-docker-version/basic · level
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/README.md#operations-and-tools) — Practised · OP@LAB-03//EX-03//ACT:compare//compare-mount · Compare the live mount destinations with the data directory and match the new container to its image and startup log. · guided · practises LVL@CMP:recover-service//inspect-mount/basic · level
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — Practised · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · Recreate only PostgreSQL, inspect the live mount and look up Ada in poll 31 after readiness. · guided · practises LVL@CMP:recover-service//inspect-mount/basic · level
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — Practised · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally.
  Replace PostgreSQL with records, then spare, then records again.
  Check the mount and vote after each replacement. · guided · practises LVL@CMP:recover-service//inspect-mount/basic · level
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/README.md#operations-and-tools) — Practised · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. · guided · practises LVL@CMP:recover-service//inspect-mount/basic · level

<a id="tool-docker-compose"></a>

### Docker Compose

- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/README.md#operations-and-tools) — Practised · OP@LAB-03//EX-02//ACT:recover//restart-hung-app · Inspect the project and logs and restart only the hung application. · guided · practises LVL@CMP:recover-service//change-container/basic · level
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/README.md#operations-and-tools) — Practised · OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · Stop and restore the database with Docker Compose for the unavailable-storage control for the same key and compare the two lookup statuses. · guided · practises LVL@CMP:recover-service//change-container/basic · level
- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-02//ACT:probe//inspect-publication-route · Inspect the running container’s publication and the Caddy route.
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · Redeploy and compare the serving revision and routes.
- [W4 · CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/README.md#assessment-coverage) — Mentioned · OP@LAB-04//EX-03//CHECK:route-demo//verify-route · Proposed, guided
- [W10 · lecture](../plans/plan/PLAN-10/plan.ncl#L19) — Mentioned

<a id="tool-pgadmin"></a>

### pgAdmin

- [W7 · lecture](../plans/plan/PLAN-07/plan.ncl#L27) — Demonstrated
- [W7 · lookup](../../lectures/lecture-07/session.ncl#L87) — Demonstrated · OP@PLAN-07//ACT:lookup//filter-choices · Identify the two key columns and filter the choices by poll and voter. · · introduces LVL@CMP:inspect-stored-state//query-pgadmin/basic · level
- [W7 · lookup](../../lectures/lecture-07/session.ncl#L87) — Demonstrated · OP@PLAN-07//ACT:lookup//join-accounts · Join accounts by voter ID. · · introduces LVL@CMP:inspect-stored-state//query-pgadmin/basic · level
- [W7 · lookup](../../lectures/lecture-07/session.ncl#L87) — Demonstrated · OP@PLAN-07//ACT:lookup//rerun-after-switch · After voter 8 switches to A in poll 41, rerun the lookup in a separate session. · · introduces LVL@CMP:inspect-stored-state//query-pgadmin/basic · level
- [W7 · group](../../lectures/lecture-07/session.ncl#L117) — Demonstrated · OP@PLAN-07//ACT:group//group-before-after · Group choices before and after filtering to poll 41. · · introduces LVL@CMP:inspect-stored-state//query-pgadmin/basic · level

<a id="tool-psql"></a>

### psql

- [W7 · ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/README.md#operations-and-tools) — Practised · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · Adapt the lookup in psql to isolate Ana’s vote before the switch. · independent · practises LVL@CMP:inspect-stored-state//query-psql/intermediate · level
- [W7 · ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/README.md#operations-and-tools) — Practised · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · Repeat the lookup in psql and compare the rows using the poll and voter filters you chose. · independent · practises LVL@CMP:inspect-stored-state//query-psql/basic · level
- [W7 · ACT@LAB-07//EX-02//join](../plans/plan/PLAN-07/README.md#operations-and-tools) — Practised · OP@LAB-07//EX-02//ACT:join//join-accounts · Join the choices to accounts and compare with the saved rows from before the switch. · guided · practises LVL@CMP:inspect-stored-state//query-psql/basic · level
- [W7 · ACT@LAB-07//EX-03//compare](../plans/plan/PLAN-07/README.md#operations-and-tools) — Practised · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · Group the choices with and without the poll filter. · guided · practises LVL@CMP:inspect-stored-state//query-psql/basic · level
- [W10 · lecture](../plans/plan/PLAN-10/plan.ncl#L19) — Mentioned

<a id="tool-nix"></a>

### Nix

- [W1 · lecture](../plans/plan/PLAN-01/plan.ncl#L20) — Demonstrated
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · practises LVL@CMP:run-known-revision//activate-shell/basic · level
- [W1 · ACT@LAB-01//EX-01//recover](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:recover//recover · Repeat activation in a fresh terminal and record any recovery steps. · guided · practises LVL@CMP:run-known-revision//activate-shell/basic · level

<a id="tool-git"></a>

### Git

- [W1 · lecture](../plans/plan/PLAN-01/plan.ncl#L20) — Demonstrated
- [W2 · lecture](../plans/plan/PLAN-02/plan.ncl#L38) — Demonstrated
- [W2 · opening-incident](../../lectures/lecture-02/session.ncl#L32) — Demonstrated · OP@PLAN-02//ACT:opening-incident//opening-incident · Mark the parent, fault and branch tip on the incident timeline. · · introduces LVL@CMP:run-known-revision//identify-checkout/basic · example
- [W2 · trace-link](../../lectures/lecture-02/session.ncl#L59) — Mentioned · OP@PLAN-02//ACT:trace-link//trace-link · Follow both labels and compare returned IDs with Ana’s latest choice.
- [W2 · prepare-change](../../lectures/lecture-02/session.ncl#L85) — Mentioned · OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs.
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L113) — Mentioned · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement.
- [W2 · ACT@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. · guided
- [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-02//ACT:trace//trace · Trace Ana’s overwrite and compare both responses with the parent and the supplied diff. · guided
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-03//ACT:review//review · Apply the reverse patch, test both links, review in pairs and match each push log to its commit. · guided
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. · guided
- [W4 · ACT@LAB-04//EX-01//verify-build](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · Connect to the assigned VM and compare the checkout with the requested commit. · guided
- [W4 · CHECK@LAB-04//EX-01//build-demo](../plans/plan/PLAN-04/README.md#assessment-coverage) — Mentioned · OP@LAB-04//EX-01//CHECK:build-demo//identify-host · Proposed, guided
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//advance-checkout · Advance the VM checkout to the supplied binding patch and inspect the diff.
- [W10 · lecture](../plans/plan/PLAN-10/plan.ncl#L19) — Mentioned

<a id="tool-github"></a>

### GitHub

- [W2 · lecture](../plans/plan/PLAN-02/plan.ncl#L38) — Demonstrated
- [W2 · prepare-change](../../lectures/lecture-02/session.ncl#L85) — Demonstrated · OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs. · · introduces LVL@CMP:prepare-change//trace-approval/basic · example
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L113) — Mentioned · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement.
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/README.md#operations-and-tools) — Practised · OP@LAB-02//EX-03//ACT:review//review · Apply the reverse patch, test both links, review in pairs and match each push log to its commit. · guided · practises LVL@CMP:prepare-change//trace-approval/basic · example
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. · guided

<a id="tool-github-actions"></a>

### GitHub Actions

- [W2 · lecture](../plans/plan/PLAN-02/plan.ncl#L38) — Demonstrated
- [W2 · prepare-change](../../lectures/lecture-02/session.ncl#L85) — Demonstrated · OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs. · · introduces LVL@CMP:interpret-ci-run//match-run/basic · example
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L113) — Mentioned · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement.
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/README.md#operations-and-tools) — Practised · OP@LAB-02//EX-03//ACT:review//review · Apply the reverse patch, test both links, review in pairs and match each push log to its commit. · guided · practises LVL@CMP:interpret-ci-run//match-run/basic · example
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. · guided
- [W8 · lecture](../plans/plan/PLAN-08/plan.ncl#L21) — Mentioned

<a id="tool-curl"></a>

### curl

- [W4 · ACT@LAB-04//EX-01//verify-build](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · Build and deploy the checkout.
  Probe the embedded revision over VM loopback. · guided
- [W4 · CHECK@LAB-04//EX-01//build-demo](../plans/plan/PLAN-04/README.md#assessment-coverage) — Mentioned · OP@LAB-04//EX-01//CHECK:build-demo//probe-build · Proposed, guided
- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-02//ACT:probe//request-loopback · Request the poll directly over VM loopback and verify its ID. · guided
- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · Predict and try the same direct request to the assigned IP from the VM and then the laptop.
  Refresh the stream after each attempt. · guided
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · Probe the running revision over VM loopback before redeploying. · guided
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · Redeploy and compare the serving revision and routes.
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//repeat-requests · Repeat all three requests one at a time. · guided
- [W4 · CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/README.md#assessment-coverage) — Mentioned · OP@LAB-04//EX-03//CHECK:route-demo//verify-route · Proposed, guided

<a id="tool-openobserve"></a>

### OpenObserve

- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding · Check the viewer binding on the VM and open the filtered OpenObserve view through SSH. · guided
- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/README.md#operations-and-tools) — Practised · OP@LAB-04//EX-02//ACT:probe//match-control-event · Match the control to a fresh event by time, path and status. · guided · practises LVL@CMP:trace-behavior//match-events/basic · example
- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · Predict and try the same direct request to the assigned IP from the VM and then the laptop.
  Refresh the stream after each attempt. · guided
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Practised · OP@LAB-04//EX-03//ACT:retest//match-events · Match the responses to fresh application events. · guided · practises LVL@CMP:trace-behavior//match-events/basic · example
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//recheck-publication · Recheck the viewer publication and refresh it through SSH. · guided
- [W4 · CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/README.md#assessment-coverage) — Mentioned · OP@LAB-04//EX-03//CHECK:route-demo//match-event · Proposed, guided
- [W5 · lecture](../plans/plan/PLAN-05/plan.ncl#L36) — Mentioned
- [W9 · lecture](../plans/plan/PLAN-09/plan.ncl#L23) — Demonstrated
- [W10 · lecture](../plans/plan/PLAN-10/plan.ncl#L19) — Mentioned

<a id="tool-python-interpreter"></a>

### Python interpreter

- [W1 · lecture](../plans/plan/PLAN-01/plan.ncl#L20) — Demonstrated
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · practises LVL@CMP:run-known-revision//verify-runtime/basic · level
- [W2 · lecture](../plans/plan/PLAN-02/plan.ncl#L38) — Demonstrated
- [W2 · trace-link](../../lectures/lecture-02/session.ncl#L59) — Mentioned · OP@PLAN-02//ACT:trace-link//trace-link · Follow both labels and compare returned IDs with Ana’s latest choice.
- [W2 · prepare-change](../../lectures/lecture-02/session.ncl#L85) — Mentioned · OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs.
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L113) — Mentioned · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement.
- [W2 · ACT@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. · guided
- [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-02//ACT:trace//trace · Trace Ana’s overwrite and compare both responses with the parent and the supplied diff. · guided
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-03//ACT:review//review · Apply the reverse patch, test both links, review in pairs and match each push log to its commit. · guided
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. · guided

<a id="tool-terminal-and-shell"></a>

### Terminal and shell

- [W1 · lecture](../plans/plan/PLAN-01/plan.ncl#L20) — Demonstrated
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · practises LVL@CMP:run-known-revision//run-command/basic · level
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · practises LVL@CMP:run-known-revision//activate-shell/basic · level
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · practises LVL@CMP:run-known-revision//verify-runtime/basic · level
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/README.md#operations-and-tools) — Assumed · OP@LAB-01//EX-01//ACT:checkout//docker-version · Only if Docker is installed, run docker version and check the Client and Server sections. · guided · requires LVL@CMP:run-known-revision//run-command/basic · level
- [W1 · ACT@LAB-01//EX-01//recover](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:recover//recover · Repeat activation in a fresh terminal and record any recovery steps. · guided · practises LVL@CMP:run-known-revision//activate-shell/basic · level
- [W1 · ACT@LAB-01//EX-03//capture](../plans/plan/PLAN-01/README.md#operations-and-tools) — Practised · OP@LAB-01//EX-03//ACT:capture//capture · Capture a working switch and a missing script with separate streams and status. · guided · practises LVL@CMP:run-known-revision//capture-process/basic · level
- [W2 · lecture](../plans/plan/PLAN-02/plan.ncl#L38) — Demonstrated
- [W2 · opening-incident](../../lectures/lecture-02/session.ncl#L32) — Mentioned · OP@PLAN-02//ACT:opening-incident//opening-incident · Mark the parent, fault and branch tip on the incident timeline.
- [W2 · trace-link](../../lectures/lecture-02/session.ncl#L59) — Mentioned · OP@PLAN-02//ACT:trace-link//trace-link · Follow both labels and compare returned IDs with Ana’s latest choice.
- [W2 · prepare-change](../../lectures/lecture-02/session.ncl#L85) — Mentioned · OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs.
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L113) — Mentioned · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement.
- [W2 · ACT@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. · guided
- [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-02//ACT:trace//trace · Trace Ana’s overwrite and compare both responses with the parent and the supplied diff. · guided
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-03//ACT:review//review · Apply the reverse patch, test both links, review in pairs and match each push log to its commit. · guided
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. · guided

<a id="tool-ssh"></a>

### SSH

- [W2 · lecture](../plans/plan/PLAN-02/plan.ncl#L38) — Demonstrated
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L113) — Mentioned · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement.
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/README.md#operations-and-tools) — Mentioned · OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. · guided
- [W4 · ACT@LAB-04//EX-01//verify-build](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · Connect to the assigned VM and compare the checkout with the requested commit. · guided
- [W4 · ACT@LAB-04//EX-01//verify-build](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · Build and deploy the checkout.
  Probe the embedded revision over VM loopback. · guided
- [W4 · CHECK@LAB-04//EX-01//build-demo](../plans/plan/PLAN-04/README.md#assessment-coverage) — Mentioned · OP@LAB-04//EX-01//CHECK:build-demo//identify-host · Proposed, guided
- [W4 · CHECK@LAB-04//EX-01//build-demo](../plans/plan/PLAN-04/README.md#assessment-coverage) — Mentioned · OP@LAB-04//EX-01//CHECK:build-demo//probe-build · Proposed, guided
- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding · Check the viewer binding on the VM and open the filtered OpenObserve view through SSH. · guided
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//advance-checkout · Advance the VM checkout to the supplied binding patch and inspect the diff.
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · Probe the running revision over VM loopback before redeploying. · guided
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · Redeploy and compare the serving revision and routes.
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/README.md#operations-and-tools) — Mentioned · OP@LAB-04//EX-03//ACT:retest//recheck-publication · Recheck the viewer publication and refresh it through SSH. · guided

<a id="tool-pytest"></a>

### pytest

- [W8 · lecture](../plans/plan/PLAN-08/plan.ncl#L21) — Demonstrated
