<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-*/plan.ncl, design/curriculum/competencies.ncl, design/competencies/cmp/*.ncl, wiki/wiki.ncl or their imports instead.
Regenerate with render_tools.py.
-->

# When do students encounter and reuse each tool?

## Where to review the schedule

- **Largest group of first exposures** · [Week 1](#week-1) · 5 · Docker, Git, Nix, Python interpreter, Terminal and shell
- **No later mapped use** · [Browser DevTools](#week-5), [FastAPI](#week-6), [GitHub](#week-2), [Nix](#week-1), [Python interpreter](#week-1), [SSH](#week-4), [curl](#week-4), [pgAdmin](#week-7), [pytest](#week-8)

Compare the [tool matrix](../curriculum/tools.md#tool-matrix) for later weeks.
Missing records can hide earlier exposure or later reuse.
Check [Lab 0 setup](../curriculum/weeks.md#lab-0-and-the-first-meeting) and [staff provisioning](../delivery/lab-lifecycle.md#environment-responsibilities) separately.
Installing software or supplying a VM alone earns no practice credit.
Week 1 Docker practice depends on installation.
A failed shell lookup gives no Docker evidence.

## Weekly exposure

Each tool counts once per week.
The New column counts first records only when all earlier weeks have complete coverage.
Reuse requires a positive earlier record, even across gaps.
A question mark marks incomplete evidence.
A dash means no public claim in that category.
Private quiz solutions contribute no tool names.

| Week           | New   | First recorded                                           | Reused                                    | Practised                                           | Individual practical |
| -------------- | ----- | -------------------------------------------------------- | ----------------------------------------- | --------------------------------------------------- | -------------------- |
| [1](#week-1)   | 5     | Docker, Git, Nix, Python interpreter, Terminal and shell | —                                         | Docker, Nix, Python interpreter, Terminal and shell | —                    |
| [2](#week-2)   | 3     | Browser, GitHub, GitHub Actions                          | Git, Terminal and shell                   | Browser, Git, GitHub, GitHub Actions                | —                    |
| [3](#week-3)   | 1     | Docker Compose                                           | Docker                                    | Docker, Docker Compose                              | —                    |
| [4](#week-4)   | 3 + ? | OpenObserve, SSH, curl, ?                                | ?                                         | OpenObserve, SSH, curl                              | —                    |
| [5](#week-5)   | ?     | Browser DevTools, Python debugger, ?                     | Browser, OpenObserve, ?                   | ?                                                   | ?                    |
| [6](#week-6)   | ?     | FastAPI, ?                                               | Python debugger, ?                        | ?                                                   | ?                    |
| [7](#week-7)   | ?     | pgAdmin, psql                                            | ?                                         | psql                                                | —                    |
| [8](#week-8)   | ?     | pytest, ?                                                | GitHub Actions, ?                         | ?                                                   | ?                    |
| [9](#week-9)   | ?     | ?                                                        | Browser, OpenObserve, ?                   | ?                                                   | ?                    |
| [10](#week-10) | ?     | ?                                                        | Docker Compose, Git, OpenObserve, psql, ? | ?                                                   | ?                    |
| [11](#week-11) | ?     | ?                                                        | ?                                         | ?                                                   | ?                    |

## How to read the operations

Mentions and demonstrations record exposure.
Assumptions require a performance.
Practice describes a planned student attempt.
Each performance contributes the tools on its exact level.
A tool-free level explicitly requires no interface.
An operation without a level makes no tool claim.
Practice checks are optional.
Individual practical checks sample students.
See the [assessment review](assessment.md) for eligibility and unresolved targets.

### Assumptions and checks without earlier practice at the same level

No warnings in the mapped operations.

## Week 1

[Weekly evidence](../plans/plan/PLAN-01/evidence.md)

- **Nix** · [W1 · lecture](../plans/plan/PLAN-01/plan.ncl#L28) — Demonstrated
- **Python interpreter** · [W1 · lecture](../plans/plan/PLAN-01/plan.ncl#L28) — Demonstrated
- **Terminal and shell** · [W1 · lecture](../plans/plan/PLAN-01/plan.ncl#L28) — Demonstrated
- **Git** · [W1 · lecture](../plans/plan/PLAN-01/plan.ncl#L28) — Demonstrated
- [W1 · predict-latest-choice](../../lectures/lecture-01/session.ncl#L29) — OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice · Model the latest-choice rule with two votes by one voter. · Demonstrated · staff · introduces LVL@CMP:explain-transformation//predict-values/basic · tool-free
- [W1 · dict-prediction](../../lectures/lecture-01/session.ncl#L58) — OP@PLAN-01//ACT:dict-prediction//dict-prediction · Trace a switch from B to A on paper. · Practised · guided · student · practises LVL@CMP:explain-transformation//predict-values/basic · tool-free
- [W1 · shell-versus-host](../../lectures/lecture-01/session.ncl#L83) — OP@PLAN-01//ACT:shell-versus-host//shell-versus-host · Compare command lookup before and after activation and capture a missing script. · Demonstrated · staff · introduces LVL@CMP:run-known-revision//interpret-run/basic · tool-free
- [W1 · fresh-checkout](../../lectures/lecture-01/session.ncl#L103) — OP@PLAN-01//ACT:fresh-checkout//verify-source · Compare the checkout path and SHA with the release, then show the staged tally change and excluded logs. · Demonstrated · staff · introduces LVL@CMP:run-known-revision//identify-checkout/basic · tool-free
- [W1 · fresh-checkout](../../lectures/lecture-01/session.ncl#L103) — OP@PLAN-01//ACT:fresh-checkout//verify-source · Compare the checkout path and SHA with the release, then show the staged tally change and excluded logs. · Demonstrated · staff · introduces LVL@CMP:prepare-change//review-diff/basic · tool-free
- [W1 · fresh-checkout](../../lectures/lecture-01/session.ncl#L103) — OP@PLAN-01//ACT:fresh-checkout//fresh-checkout · Demonstrate the clean switch and contrast the changed result with the missing file. · Demonstrated · staff · introduces LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- **Terminal and shell** · [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · student · practises LVL@CMP:run-known-revision//run-command/basic
- **Terminal and shell** · [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · student · practises LVL@CMP:run-known-revision//activate-shell/basic
- **Nix** · [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · student · practises LVL@CMP:run-known-revision//activate-shell/basic
- **Terminal and shell** · [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · student · practises LVL@CMP:run-known-revision//verify-runtime/basic
- **Python interpreter** · [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · guided · student · practises LVL@CMP:run-known-revision//verify-runtime/basic
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · Practised · guided · student · practises LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — OP@LAB-01//EX-01//ACT:checkout//checkout · Fork the release, verify a clean clone, activate the shell and run the first vote. · Practised · guided · student · practises LVL@CMP:run-known-revision//identify-checkout/basic · tool-free
- **Terminal and shell** · [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Assumed · OP@LAB-01//EX-01//ACT:checkout//docker-version · Only if Docker is installed, run docker version and check the Client and Server sections. · guided · student · requires LVL@CMP:run-known-revision//run-command/basic
- **Docker** · [W1 · ACT@LAB-01//EX-01//checkout](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:checkout//docker-version · Only if Docker is installed, run docker version and check the Client and Server sections. · guided · student · practises LVL@CMP:run-known-revision//read-docker-version/basic
- **Terminal and shell** · [W1 · ACT@LAB-01//EX-01//recover](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:recover//recover · Repeat activation in a fresh terminal and record any recovery steps. · guided · student · practises LVL@CMP:run-known-revision//activate-shell/basic
- **Nix** · [W1 · ACT@LAB-01//EX-01//recover](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-01//ACT:recover//recover · Repeat activation in a fresh terminal and record any recovery steps. · guided · student · practises LVL@CMP:run-known-revision//activate-shell/basic
- [W1 · ACT@LAB-01//EX-01//recover](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — OP@LAB-01//EX-01//ACT:recover//recover · Repeat activation in a fresh terminal and record any recovery steps. · Practised · guided · student · practises LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · CHECK@LAB-01//EX-01//restart](../plans/plan/PLAN-01/evidence.md#assessment-coverage) — OP@LAB-01//EX-01//CHECK:restart//show · Practice check · Proposed, guided · student · assesses LVL@CMP:run-known-revision//verify-runtime/basic · Terminal and shell
- [W1 · CHECK@LAB-01//EX-01//restart](../plans/plan/PLAN-01/evidence.md#assessment-coverage) — OP@LAB-01//EX-01//CHECK:restart//show · Practice check · Proposed, guided · student · assesses LVL@CMP:run-known-revision//verify-runtime/basic · Python interpreter
- [W1 · CHECK@LAB-01//EX-01//restart](../plans/plan/PLAN-01/evidence.md#assessment-coverage) — OP@LAB-01//EX-01//CHECK:restart//show · Practice check · Proposed, guided · student · assesses LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · ACT@LAB-01//EX-02//trace](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — OP@LAB-01//EX-02//ACT:trace//trace · Predict both writes to Ana’s key and compare the first and switch runs. · Practised · guided · student · practises LVL@CMP:explain-transformation//predict-values/basic · tool-free
- [W1 · CHECK@LAB-01//EX-02//overwrite](../plans/plan/PLAN-01/evidence.md#assessment-coverage) — OP@LAB-01//EX-02//CHECK:overwrite//show · Practice check · Proposed, guided · student · assesses LVL@CMP:explain-transformation//predict-values/basic · tool-free
- **Terminal and shell** · [W1 · ACT@LAB-01//EX-03//capture](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — Practised · OP@LAB-01//EX-03//ACT:capture//capture · Capture a working switch and a missing script with separate streams and status. · guided · student · practises LVL@CMP:run-known-revision//capture-process/basic
- [W1 · ACT@LAB-01//EX-03//capture](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — OP@LAB-01//EX-03//ACT:capture//capture · Capture a working switch and a missing script with separate streams and status. · Practised · guided · student · practises LVL@CMP:run-known-revision//start-and-check/basic · tool-free
- [W1 · ACT@LAB-01//EX-03//compare](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — OP@LAB-01//EX-03//ACT:compare//compare · Review the staged change, compare both cases and reverse the patch. · Practised · guided · student · practises LVL@CMP:run-known-revision//interpret-run/basic · tool-free
- [W1 · ACT@LAB-01//EX-03//compare](../plans/plan/PLAN-01/evidence.md#operations-and-tools) — OP@LAB-01//EX-03//ACT:compare//compare · Review the staged change, compare both cases and reverse the patch. · Practised · guided · student · practises LVL@CMP:prepare-change//review-diff/basic · tool-free
- [W1 · CHECK@LAB-01//EX-03//classify](../plans/plan/PLAN-01/evidence.md#assessment-coverage) — OP@LAB-01//EX-03//CHECK:classify//show · Practice check · Proposed, guided · student · assesses LVL@CMP:run-known-revision//interpret-run/basic · tool-free

## Week 2

[Weekly evidence](../plans/plan/PLAN-02/evidence.md)

Quiz target mapping needs review.

- **Browser** · [W2 · lecture](../plans/plan/PLAN-02/plan.ncl#L42) — Demonstrated
- **Browser** · [W2 · trace-link](../../lectures/lecture-02/session.ncl#L52) — Demonstrated · OP@PLAN-02//ACT:trace-link//trace-link · Follow both labels in the browser and compare the displayed destinations and revisions with the expected results. · staff · introduces LVL@CMP:trace-behavior//follow-links/basic
- [W2 · trace-link](../../lectures/lecture-02/session.ncl#L52) — OP@PLAN-02//ACT:trace-link//trace-link · Follow both labels in the browser and compare the displayed destinations and revisions with the expected results. · Demonstrated · staff · introduces LVL@CMP:trace-behavior//compare-trace/basic · tool-free
- [W2 · prepare-change](../../lectures/lecture-02/session.ncl#L72) — OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs. · Demonstrated · staff · introduces LVL@CMP:prepare-change//trace-approval/basic · tool-free
- [W2 · prepare-change](../../lectures/lecture-02/session.ncl#L72) — OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs. · Demonstrated · staff · introduces LVL@CMP:interpret-ci-run//match-run/basic · tool-free
- **Browser** · [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L92) — Demonstrated · OP@PLAN-02//ACT:verify-deployment//verify-deployment · Follow both links in the laptop browser before and after VM replacement and compare the displayed IDs with the merge. · staff · introduces LVL@CMP:trace-behavior//follow-links/basic
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L92) — OP@PLAN-02//ACT:verify-deployment//verify-deployment · Follow both links in the laptop browser before and after VM replacement and compare the displayed IDs with the merge. · Demonstrated · staff · introduces LVL@CMP:verify-deployment//match-build/basic · tool-free
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L92) — OP@PLAN-02//ACT:verify-deployment//verify-deployment · Follow both links in the laptop browser before and after VM replacement and compare the displayed IDs with the merge. · Demonstrated · staff · introduces LVL@CMP:verify-deployment//replay-endpoint/basic · tool-free
- [W2 · verify-deployment](../../lectures/lecture-02/session.ncl#L92) — OP@PLAN-02//ACT:verify-deployment//verify-deployment · Follow both links in the laptop browser before and after VM replacement and compare the displayed IDs with the merge. · Demonstrated · staff · introduces LVL@CMP:verify-deployment//report-findings/basic · tool-free
- **Terminal and shell** · [W2 · ACT@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Assumed · OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. · guided · student · requires LVL@CMP:run-known-revision//run-command/basic
- **Browser** · [W2 · ACT@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Practised · OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. · guided · student · practises LVL@CMP:trace-behavior//follow-links/basic
- [W2 · ACT@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. · Practised · guided · student · practises LVL@CMP:verify-deployment//compare-release/basic · tool-free
- [W2 · ACT@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. · Practised · guided · student · practises LVL@CMP:reproduce-discrepancy//find-control/basic · tool-free
- [W2 · CHECK@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-01//CHECK:baseline//show · Practice check · Proposed, guided · student · assesses LVL@CMP:verify-deployment//compare-release/basic · tool-free
- [W2 · CHECK@LAB-02//EX-01//baseline](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-01//CHECK:baseline//show · Practice check · Proposed, guided · student · assesses LVL@CMP:reproduce-discrepancy//find-control/basic · tool-free
- **Terminal and shell** · [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Assumed · OP@LAB-02//EX-02//ACT:trace//trace · Compare the regression with its parent and check the supplied patch in reverse.
  Trace Ana’s overwrite and compare both browser responses with the parent and the supplied diff. · guided · student · requires LVL@CMP:run-known-revision//run-command/basic
- **Git** · [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Practised · OP@LAB-02//EX-02//ACT:trace//trace · Compare the regression with its parent and check the supplied patch in reverse.
  Trace Ana’s overwrite and compare both browser responses with the parent and the supplied diff. · guided · student · practises LVL@CMP:prepare-change//check-reversal/basic
- **Browser** · [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Practised · OP@LAB-02//EX-02//ACT:trace//trace · Compare the regression with its parent and check the supplied patch in reverse.
  Trace Ana’s overwrite and compare both browser responses with the parent and the supplied diff. · guided · student · practises LVL@CMP:trace-behavior//follow-links/basic
- [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-02//ACT:trace//trace · Compare the regression with its parent and check the supplied patch in reverse.
  Trace Ana’s overwrite and compare both browser responses with the parent and the supplied diff. · Practised · guided · student · practises LVL@CMP:explain-transformation//check-execution/basic · tool-free
- [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-02//ACT:trace//trace · Compare the regression with its parent and check the supplied patch in reverse.
  Trace Ana’s overwrite and compare both browser responses with the parent and the supplied diff. · Practised · guided · student · practises LVL@CMP:reproduce-discrepancy//replay-symptom/basic · tool-free
- [W2 · ACT@LAB-02//EX-02//trace](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-02//ACT:trace//trace · Compare the regression with its parent and check the supplied patch in reverse.
  Trace Ana’s overwrite and compare both browser responses with the parent and the supplied diff. · Practised · guided · student · practises LVL@CMP:trace-behavior//compare-trace/basic · tool-free
- [W2 · CHECK@LAB-02//EX-02//trace](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-02//CHECK:trace//show · Practice check · Proposed, guided · student · assesses LVL@CMP:explain-transformation//check-execution/basic · tool-free
- [W2 · CHECK@LAB-02//EX-02//trace](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-02//CHECK:trace//show · Practice check · Proposed, guided · student · assesses LVL@CMP:trace-behavior//compare-trace/basic · tool-free
- **Terminal and shell** · [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Assumed · OP@LAB-02//EX-03//ACT:review//review · Stage the reverse patch and test both links.
  Check the PR target, observe the blocked merge and match the reviewer to the approved head.
  Read event, ref, checkout and tally output in the branch and main push runs. · guided · student · requires LVL@CMP:run-known-revision//run-command/basic
- **Git** · [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Practised · OP@LAB-02//EX-03//ACT:review//review · Stage the reverse patch and test both links.
  Check the PR target, observe the blocked merge and match the reviewer to the approved head.
  Read event, ref, checkout and tally output in the branch and main push runs. · guided · student · practises LVL@CMP:prepare-change//stage-edits/basic
- **GitHub** · [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Practised · OP@LAB-02//EX-03//ACT:review//review · Stage the reverse patch and test both links.
  Check the PR target, observe the blocked merge and match the reviewer to the approved head.
  Read event, ref, checkout and tally output in the branch and main push runs. · guided · student · practises LVL@CMP:prepare-change//review-pull-request/basic
- **GitHub Actions** · [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Practised · OP@LAB-02//EX-03//ACT:review//review · Stage the reverse patch and test both links.
  Check the PR target, observe the blocked merge and match the reviewer to the approved head.
  Read event, ref, checkout and tally output in the branch and main push runs. · guided · student · practises LVL@CMP:interpret-ci-run//read-actions/basic
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-03//ACT:review//review · Stage the reverse patch and test both links.
  Check the PR target, observe the blocked merge and match the reviewer to the approved head.
  Read event, ref, checkout and tally output in the branch and main push runs. · Practised · guided · student · practises LVL@CMP:prepare-change//review-diff/basic · tool-free
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-03//ACT:review//review · Stage the reverse patch and test both links.
  Check the PR target, observe the blocked merge and match the reviewer to the approved head.
  Read event, ref, checkout and tally output in the branch and main push runs. · Practised · guided · student · practises LVL@CMP:prepare-change//trace-approval/basic · tool-free
- [W2 · ACT@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-03//ACT:review//review · Stage the reverse patch and test both links.
  Check the PR target, observe the blocked merge and match the reviewer to the approved head.
  Read event, ref, checkout and tally output in the branch and main push runs. · Practised · guided · student · practises LVL@CMP:interpret-ci-run//match-run/basic · tool-free
- [W2 · CHECK@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-03//CHECK:review//show · Practice check · Proposed, guided · student · assesses LVL@CMP:prepare-change//review-diff/basic · tool-free
- [W2 · CHECK@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-03//CHECK:review//show · Practice check · Proposed, guided · student · assesses LVL@CMP:prepare-change//trace-approval/basic · tool-free
- [W2 · CHECK@LAB-02//EX-03//review](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-03//CHECK:review//show · Practice check · Proposed, guided · student · assesses LVL@CMP:interpret-ci-run//match-run/basic · tool-free
- **Terminal and shell** · [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Assumed · OP@LAB-02//EX-04//ACT:staging//staging · Check the VM checkout and compare laptop responses before and after deployment.
  Reopen both links from the list and compare destinations and visible build IDs after replacement. · guided · student · requires LVL@CMP:run-known-revision//run-command/basic
- **Browser** · [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — Practised · OP@LAB-02//EX-04//ACT:staging//staging · Check the VM checkout and compare laptop responses before and after deployment.
  Reopen both links from the list and compare destinations and visible build IDs after replacement. · guided · student · practises LVL@CMP:trace-behavior//follow-links/basic
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-04//ACT:staging//staging · Check the VM checkout and compare laptop responses before and after deployment.
  Reopen both links from the list and compare destinations and visible build IDs after replacement. · Practised · guided · student · practises LVL@CMP:run-known-revision//identify-checkout/basic · tool-free
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-04//ACT:staging//staging · Check the VM checkout and compare laptop responses before and after deployment.
  Reopen both links from the list and compare destinations and visible build IDs after replacement. · Practised · guided · student · practises LVL@CMP:verify-deployment//match-build/basic · tool-free
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-04//ACT:staging//staging · Check the VM checkout and compare laptop responses before and after deployment.
  Reopen both links from the list and compare destinations and visible build IDs after replacement. · Practised · guided · student · practises LVL@CMP:verify-deployment//replay-endpoint/basic · tool-free
- [W2 · ACT@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#operations-and-tools) — OP@LAB-02//EX-04//ACT:staging//staging · Check the VM checkout and compare laptop responses before and after deployment.
  Reopen both links from the list and compare destinations and visible build IDs after replacement. · Practised · guided · student · practises LVL@CMP:verify-deployment//report-findings/basic · tool-free
- [W2 · CHECK@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-04//CHECK:staging//show · Practice check · Proposed, guided · student · assesses LVL@CMP:verify-deployment//match-build/basic · tool-free
- [W2 · CHECK@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-04//CHECK:staging//show · Practice check · Proposed, guided · student · assesses LVL@CMP:verify-deployment//replay-endpoint/basic · tool-free
- [W2 · CHECK@LAB-02//EX-04//staging](../plans/plan/PLAN-02/evidence.md#assessment-coverage) — OP@LAB-02//EX-04//CHECK:staging//show · Practice check · Proposed, guided · student · assesses LVL@CMP:verify-deployment//report-findings/basic · tool-free

## Week 3

[Weekly evidence](../plans/plan/PLAN-03/evidence.md)

Quiz target mapping needs review.

- [W3 · isolate](../../lectures/lecture-03/session.ncl#L26) — OP@PLAN-03//ACT:isolate//mark-stalled-service · Mark the stalled service and compare the database ID and start time across the timeout. · Demonstrated · staff · introduces LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · layers](../../lectures/lecture-03/session.ncl#L46) — OP@PLAN-03//ACT:layers//trace-writes · Match each write path to its mount destination and name the source, or identify the writable layer. · Demonstrated · staff · introduces LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · predict-storage](../../lectures/lecture-03/session.ncl#L74) — OP@PLAN-03//ACT:predict-storage//locate-writes · Locate each write on the storage diagram. · Assumed · student · requires LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-01//baseline](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · Start the services, inspect their IDs and database uptime and look up Ada’s choice. · Practised · guided · student · practises LVL@CMP:recover-service//capture-baseline/basic · tool-free
- [W3 · CHECK@LAB-03//EX-01//baseline](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-01//CHECK:baseline//show · Practice check · Proposed, guided · student · assesses LVL@CMP:recover-service//capture-baseline/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//record-baseline · Record both container IDs and uptimes and look up Ada in poll 31. · Practised · guided · student · practises LVL@CMP:recover-service//capture-baseline/basic · tool-free
- **Docker Compose** · [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — Practised · OP@LAB-03//EX-02//ACT:recover//restart-hung-app · Inspect the project and logs and restart only the hung application. · guided · student · practises LVL@CMP:recover-service//change-container/basic
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//restart-hung-app · Inspect the project and logs and restart only the hung application. · Practised · guided · student · practises LVL@CMP:recover-service//isolate-restart/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//retry-and-verify · Retry the save, look up the original vote and compare database identity and uptime. · Practised · guided · student · practises LVL@CMP:recover-service//retry-save/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//retry-and-verify · Retry the save, look up the original vote and compare database identity and uptime. · Practised · guided · student · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-02//recover](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-02//ACT:recover//retry-and-verify · Retry the save, look up the original vote and compare database identity and uptime. · Practised · guided · student · practises LVL@CMP:recover-service//verify-recovery/basic · tool-free
- [W3 · CHECK@LAB-03//EX-02//recovery-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-02//CHECK:recovery-demo//retry · Individual practical · Proposed, guided · student · assesses LVL@CMP:recover-service//retry-save/basic · tool-free
- [W3 · CHECK@LAB-03//EX-02//recovery-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services · Individual practical · Proposed, guided · student · assesses LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · CHECK@LAB-03//EX-02//recovery-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services · Individual practical · Proposed, guided · student · assesses LVL@CMP:recover-service//verify-recovery/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//restart-postgresql · Restart only PostgreSQL.
  After readiness, compare IDs and uptimes and look up Ada in poll 31. · Practised · guided · student · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//restart-postgresql · Restart only PostgreSQL.
  After readiness, compare IDs and uptimes and look up Ada in poll 31. · Practised · guided · student · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//replace-postgresql · Replace only PostgreSQL.
  After readiness, compare IDs and uptimes and repeat the lookup. · Practised · guided · student · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//replace-postgresql · Replace only PostgreSQL.
  After readiness, compare IDs and uptimes and repeat the lookup. · Practised · guided · student · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- **Docker Compose** · [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — Practised · OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · Stop and restore the database with Docker Compose for the unavailable-storage control for the same key and compare the two lookup statuses. · guided · student · practises LVL@CMP:recover-service//change-container/basic
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//compare-mount · Compare the live mount destinations with the data directory and match the new container to its image and startup log. · Practised · guided · student · practises LVL@CMP:recover-service//map-write/basic · tool-free
- **Docker** · [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — Practised · OP@LAB-03//EX-03//ACT:compare//compare-mount · Compare the live mount destinations with the data directory and match the new container to its image and startup log. · guided · student · practises LVL@CMP:recover-service//inspect-mount/basic
- [W3 · ACT@LAB-03//EX-03//compare](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-03//ACT:compare//compare-mount · Compare the live mount destinations with the data directory and match the new container to its image and startup log. · Practised · guided · student · practises LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W3 · CHECK@LAB-03//EX-03//storage](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-03//CHECK:storage//show · Practice check · Proposed, guided · student · assesses LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · CHECK@LAB-03//EX-03//storage](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-03//CHECK:storage//show · Practice check · Proposed, guided · student · assesses LVL@CMP:recover-service//compare-instances/basic · tool-free
- [W3 · CHECK@LAB-03//EX-03//storage](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-03//CHECK:storage//show · Practice check · Proposed, guided · student · assesses LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · Recreate only PostgreSQL, inspect the live mount and look up Ada in poll 31 after readiness. · Practised · guided · student · practises LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · Recreate only PostgreSQL, inspect the live mount and look up Ada in poll 31 after readiness. · Practised · guided · student · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- **Docker** · [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — Practised · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · Recreate only PostgreSQL, inspect the live mount and look up Ada in poll 31 after readiness. · guided · student · practises LVL@CMP:recover-service//inspect-mount/basic
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally.
  Replace PostgreSQL with records, then spare, then records again.
  Check the mount and vote after each replacement. · Practised · guided · student · practises LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally.
  Replace PostgreSQL with records, then spare, then records again.
  Check the mount and vote after each replacement. · Practised · guided · student · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- **Docker** · [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — Practised · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally.
  Replace PostgreSQL with records, then spare, then records again.
  Check the mount and vote after each replacement. · guided · student · practises LVL@CMP:recover-service//inspect-mount/basic
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally.
  Replace PostgreSQL with records, then spare, then records again.
  Check the mount and vote after each replacement. · Practised · guided · student · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. · Practised · guided · student · practises LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. · Practised · guided · student · practises LVL@CMP:recover-service//compare-instances/basic · tool-free
- **Docker** · [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — Practised · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. · guided · student · practises LVL@CMP:recover-service//inspect-mount/basic
- [W3 · ACT@LAB-03//EX-04//repair](../plans/plan/PLAN-03/evidence.md#operations-and-tools) — OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. · Practised · guided · student · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W3 · CHECK@LAB-03//EX-04//mount-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · Individual practical · Proposed, guided · student · assesses LVL@CMP:recover-service//map-write/basic · tool-free
- [W3 · CHECK@LAB-03//EX-04//mount-demo](../plans/plan/PLAN-03/evidence.md#assessment-coverage) — OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount · Individual practical · Proposed, guided · student · assesses LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free

## Week 4

[Weekly evidence](../plans/plan/PLAN-04/evidence.md)

Incomplete coverage · Demonstrated, Mentioned

Quiz target mapping needs review.

- **SSH** · [W4 · ACT@LAB-04//EX-01//verify-build](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — Practised · OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · Connect to the assigned VM and compare the checkout with the requested commit. · guided · student · practises LVL@CMP:run-known-revision//connect-host/basic
- [W4 · ACT@LAB-04//EX-01//verify-build](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · Connect to the assigned VM and compare the checkout with the requested commit. · Practised · guided · student · practises LVL@CMP:run-known-revision//identify-checkout/basic · tool-free
- [W4 · ACT@LAB-04//EX-01//verify-build](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · Build and deploy the checkout.
  Probe the embedded revision over VM loopback. · Practised · guided · student · practises LVL@CMP:verify-deployment//compare-release/basic · tool-free
- [W4 · CHECK@LAB-04//EX-01//build-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) — OP@LAB-04//EX-01//CHECK:build-demo//identify-host · Individual practical · Proposed, guided · student · assesses LVL@CMP:run-known-revision//identify-checkout/basic · tool-free
- [W4 · CHECK@LAB-04//EX-01//build-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) — OP@LAB-04//EX-01//CHECK:build-demo//probe-build · Individual practical · Proposed, guided · student · assesses LVL@CMP:verify-deployment//compare-release/basic · tool-free
- **curl** · [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — Practised · OP@LAB-04//EX-02//ACT:probe//request-loopback · Request the poll directly over VM loopback and verify its ID. · guided · student · practises LVL@CMP:localize-reachability-failure//probe-curl/basic
- **OpenObserve** · [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — Practised · OP@LAB-04//EX-02//ACT:probe//match-control-event · Match the control to a fresh event by time, path and status. · guided · student · practises LVL@CMP:trace-behavior//read-view/basic
- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — OP@LAB-04//EX-02//ACT:probe//match-control-event · Match the control to a fresh event by time, path and status. · Practised · guided · student · practises LVL@CMP:trace-behavior//correlate-response/basic · tool-free
- **curl** · [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — Practised · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · Predict and try the same direct request to the assigned IP from the VM and then the laptop.
  Refresh the stream after each attempt. · guided · student · practises LVL@CMP:localize-reachability-failure//probe-curl/basic
- **OpenObserve** · [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — Practised · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · Predict and try the same direct request to the assigned IP from the VM and then the laptop.
  Refresh the stream after each attempt. · guided · student · practises LVL@CMP:trace-behavior//read-view/basic
- [W4 · ACT@LAB-04//EX-02//probe](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · Predict and try the same direct request to the assigned IP from the VM and then the laptop.
  Refresh the stream after each attempt. · Practised · guided · student · practises LVL@CMP:localize-reachability-failure//compare-probes/basic · tool-free
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · Probe the running revision over VM loopback before redeploying. · Practised · guided · student · practises LVL@CMP:verify-deployment//compare-release/basic · tool-free
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · Redeploy and compare the serving revision and routes. · Assumed · student · requires LVL@CMP:verify-deployment//compare-release/basic · tool-free
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — OP@LAB-04//EX-03//ACT:retest//repeat-requests · Repeat all three requests one at a time. · Practised · guided · student · practises LVL@CMP:localize-reachability-failure//verify-route/basic · tool-free
- **OpenObserve** · [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — Practised · OP@LAB-04//EX-03//ACT:retest//match-events · Match the responses to fresh application events. · guided · student · practises LVL@CMP:trace-behavior//read-view/basic
- [W4 · ACT@LAB-04//EX-03//retest](../plans/plan/PLAN-04/evidence.md#operations-and-tools) — OP@LAB-04//EX-03//ACT:retest//match-events · Match the responses to fresh application events. · Practised · guided · student · practises LVL@CMP:trace-behavior//correlate-response/basic · tool-free
- [W4 · CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) — OP@LAB-04//EX-03//CHECK:route-demo//verify-route · Individual practical · Proposed, guided · student · assesses LVL@CMP:localize-reachability-failure//verify-route/basic · tool-free
- [W4 · CHECK@LAB-04//EX-03//route-demo](../plans/plan/PLAN-04/evidence.md#assessment-coverage) — OP@LAB-04//EX-03//CHECK:route-demo//match-event · Individual practical · Proposed, guided · student · assesses LVL@CMP:trace-behavior//correlate-response/basic · tool-free

## Week 5

[Weekly evidence](../plans/plan/PLAN-05/evidence.md)

Incomplete coverage · Assumed, Individual practical, Practised

Quiz target mapping needs review.

- **Browser DevTools** · [W5 · lecture](../plans/plan/PLAN-05/plan.ncl#L34) — Mentioned
- **OpenObserve** · [W5 · lecture](../plans/plan/PLAN-05/plan.ncl#L34) — Mentioned
- **Browser** · [W5 · lecture](../plans/plan/PLAN-05/plan.ncl#L34) — Mentioned
- **Python debugger** · [W5 · lecture](../plans/plan/PLAN-05/plan.ncl#L34) — Demonstrated

## Week 6

[Weekly evidence](../plans/plan/PLAN-06/evidence.md)

Incomplete coverage · Assumed, Individual practical, Practised

- **FastAPI** · [W6 · lecture](../plans/plan/PLAN-06/plan.ncl#L19) — Mentioned
- **Python debugger** · [W6 · lecture](../plans/plan/PLAN-06/plan.ncl#L19) — Demonstrated

## Week 7

[Weekly evidence](../plans/plan/PLAN-07/evidence.md)

Quiz target mapping needs review.

- **pgAdmin** · [W7 · lecture](../plans/plan/PLAN-07/plan.ncl#L27) — Demonstrated
- **pgAdmin** · [W7 · lookup](../../lectures/lecture-07/session.ncl#L73) — Demonstrated · OP@PLAN-07//ACT:lookup//filter-choices · Identify the two key columns and filter the choices by poll and voter. · staff · introduces LVL@CMP:inspect-stored-state//query-pgadmin/basic
- [W7 · lookup](../../lectures/lecture-07/session.ncl#L73) — OP@PLAN-07//ACT:lookup//filter-choices · Identify the two key columns and filter the choices by poll and voter. · Demonstrated · staff · introduces LVL@CMP:inspect-stored-state//select-record/basic · tool-free
- **pgAdmin** · [W7 · lookup](../../lectures/lecture-07/session.ncl#L73) — Demonstrated · OP@PLAN-07//ACT:lookup//join-accounts · Join accounts by voter ID. · staff · introduces LVL@CMP:inspect-stored-state//query-pgadmin/basic
- **pgAdmin** · [W7 · lookup](../../lectures/lecture-07/session.ncl#L73) — Demonstrated · OP@PLAN-07//ACT:lookup//rerun-after-switch · After voter 8 switches to A in poll 41, rerun the lookup in a separate session. · staff · introduces LVL@CMP:inspect-stored-state//query-pgadmin/basic
- [W7 · lookup](../../lectures/lecture-07/session.ncl#L73) — OP@PLAN-07//ACT:lookup//rerun-after-switch · After voter 8 switches to A in poll 41, rerun the lookup in a separate session. · Demonstrated · staff · introduces LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- **pgAdmin** · [W7 · group](../../lectures/lecture-07/session.ncl#L102) — Demonstrated · OP@PLAN-07//ACT:group//group-before-after · Group choices before and after filtering to poll 41. · staff · introduces LVL@CMP:inspect-stored-state//query-pgadmin/basic
- [W7 · group](../../lectures/lecture-07/session.ncl#L102) — OP@PLAN-07//ACT:group//group-before-after · Group choices before and after filtering to poll 41. · Demonstrated · staff · introduces LVL@CMP:reconcile-metric//match-population/basic · tool-free
- [W7 · forecast-counts](../../lectures/lecture-07/session.ncl#L117) — OP@PLAN-07//ACT:forecast-counts//trace-divergence · Trace stored choices through tally input and output to the API response. · Practised · guided · student · practises LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W7 · forecast-counts](../../lectures/lecture-07/session.ncl#L117) — OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · Judge the switch-back case alone against total-only and per-choice oracles. · Practised · independent · student · practises LVL@CMP:evaluate-check//find-escape/basic · tool-free
- [W7 · ACT@LAB-07//EX-01//start](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-01//ACT:start//reload-and-match · Reload as Mira, check both polls and match the response ID to the logged request and revision. · Practised · guided · student · practises LVL@CMP:run-known-revision//check-fixture/basic · tool-free
- [W7 · ACT@LAB-07//EX-01//start](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-01//ACT:start//reload-and-match · Reload as Mira, check both polls and match the response ID to the logged request and revision. · Practised · guided · student · practises LVL@CMP:trace-behavior//match-response/basic · tool-free
- [W7 · CHECK@LAB-07//EX-01//baseline-check](../plans/plan/PLAN-07/evidence.md#assessment-coverage) — OP@LAB-07//EX-01//CHECK:baseline-check//show-polls · Practice check · Proposed, guided · student · assesses LVL@CMP:run-known-revision//check-fixture/basic · tool-free
- [W7 · CHECK@LAB-07//EX-01//baseline-check](../plans/plan/PLAN-07/evidence.md#assessment-coverage) — OP@LAB-07//EX-01//CHECK:baseline-check//match-request · Practice check · Proposed, guided · student · assesses LVL@CMP:trace-behavior//match-response/basic · tool-free
- **psql** · [W7 · ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — Practised · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · Adapt the lookup in psql to isolate Ana’s vote before the switch. · independent · student · practises LVL@CMP:inspect-stored-state//query-psql/intermediate
- **psql** · [W7 · ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — Practised · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · Repeat the lookup in psql and compare the rows using the poll and voter filters you chose. · independent · student · practises LVL@CMP:inspect-stored-state//query-psql/basic
- [W7 · ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · Repeat the lookup in psql and compare the rows using the poll and voter filters you chose. · Practised · independent · student · practises LVL@CMP:inspect-stored-state//compare-rows/intermediate · tool-free
- [W7 · ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:inspect//locate-handler · Locate the vote handler in source. · Assumed · student · requires LVL@CMP:locate-code//find-handler/basic · tool-free
- **psql** · [W7 · ACT@LAB-07//EX-02//join](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — Practised · OP@LAB-07//EX-02//ACT:join//join-accounts · Join the choices to accounts and compare with the saved rows from before the switch. · guided · student · practises LVL@CMP:inspect-stored-state//query-psql/basic
- [W7 · ACT@LAB-07//EX-02//join](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:join//join-accounts · Join the choices to accounts and compare with the saved rows from before the switch. · Practised · guided · student · practises LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//join](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:join//match-request-id · Match the vote response’s X-Request-ID to the server event. · Practised · guided · student · practises LVL@CMP:trace-behavior//match-events/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//join](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:join//trace-handler-write · Trace the event to the write in the handler. · Practised · guided · student · practises LVL@CMP:locate-code//find-handler/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//page](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:page//follow-results-handler · Follow the results handler to the poll filter and tally. · Practised · guided · student · practises LVL@CMP:locate-code//follow-calls/basic · tool-free
- [W7 · ACT@LAB-07//EX-02//page](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-02//ACT:page//compare-displayed-counts · Refresh poll 17, identify the response that supplied the displayed counts and compare both sets of counts with the prediction. · Practised · guided · student · practises LVL@CMP:reconcile-metric//recompute-metric/basic · tool-free
- [W7 · CHECK@LAB-07//EX-02//filter-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage) — OP@LAB-07//EX-02//CHECK:filter-demo//match-switch · Individual practical · Agreed, guided · student · assesses LVL@CMP:trace-behavior//match-events/basic · tool-free
- [W7 · CHECK@LAB-07//EX-02//filter-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage) — OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices · Individual practical · Agreed, guided · student · assesses LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//predict](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · Predict Ana’s stored choice under each explanation. · Practised · independent · student · practises LVL@CMP:diagnose-discrepancy//compare-causes/basic · tool-free
- **psql** · [W7 · ACT@LAB-07//EX-03//compare](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — Practised · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · Group the choices with and without the poll filter. · guided · student · practises LVL@CMP:inspect-stored-state//query-psql/basic
- [W7 · ACT@LAB-07//EX-03//compare](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · Group the choices with and without the poll filter. · Practised · guided · student · practises LVL@CMP:reconcile-metric//match-population/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//compare](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts · Predict both faulty counts and the working tally before running the script. · Practised · guided · student · practises LVL@CMP:reconcile-metric//recompute-metric/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//compare](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · Record the inputs and counts for the change, candidate A and the restored baseline. · Practised · guided · student · practises LVL@CMP:trace-behavior//compare-trace/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//explain](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · Compare the two recorded tallies for poll 17 with the SQL rows. · Practised · guided · student · practises LVL@CMP:reconcile-metric//recompute-metric/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//explain](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · Compare the two recorded tallies for poll 17 with the SQL rows. · Practised · guided · student · practises LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W7 · ACT@LAB-07//EX-03//explain](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · Refresh as Ana and compare the live results response with the replay. · Practised · guided · student · practises LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · tool-free
- [W7 · CHECK@LAB-07//EX-03//replay-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage) — OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs · Individual practical · Proposed, guided · student · assesses LVL@CMP:reconcile-metric//match-population/basic · tool-free
- [W7 · CHECK@LAB-07//EX-03//replay-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage) — OP@LAB-07//EX-03//CHECK:replay-demo//compare-tallies · Individual practical · Proposed, guided · student · assesses LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//choose](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · Choose a pair and predict the required counts and both candidates’ outputs. · Practised · guided · student · practises LVL@CMP:evaluate-repairs//predict-patches/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//judge](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:judge//run-both-functions · Run both functions on identical inputs and compare totals and per-choice counts. · Practised · guided · student · practises LVL@CMP:evaluate-repairs//compare-runs/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//judge](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · Give a verdict for each function and rerun the chosen function on both cases. · Practised · guided · student · practises LVL@CMP:evaluate-repairs//judge-criteria/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//judge](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · Give a verdict for each function and rerun the chosen function on both cases. · Practised · guided · student · practises LVL@CMP:judge-compliance//judge-observations/basic · tool-free
- [W7 · ACT@LAB-07//EX-04//vary](../plans/plan/PLAN-07/evidence.md#operations-and-tools) — OP@LAB-07//EX-04//ACT:vary//predict-partner-output · Predict their outputs for the partner’s input and run the revised check. · Practised · guided · student · practises LVL@CMP:evaluate-check//strengthen-check/basic · tool-free
- [W7 · CHECK@LAB-07//EX-04//repeat-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage) — OP@LAB-07//EX-04//CHECK:repeat-demo//compare-candidates · Individual practical · Agreed, guided · student · assesses LVL@CMP:evaluate-check//find-escape/basic · tool-free
- [W7 · CHECK@LAB-07//EX-04//claim](../plans/plan/PLAN-07/evidence.md#assessment-coverage) — OP@LAB-07//EX-04//CHECK:claim//bound-claim · Practice check · Proposed, unknown · student · assesses LVL@CMP:evaluate-check//find-escape/basic · tool-free

## Week 8

[Weekly evidence](../plans/plan/PLAN-08/evidence.md)

Incomplete coverage · Assumed, Individual practical, Practised

Quiz target mapping needs review.

- **GitHub Actions** · [W8 · lecture](../plans/plan/PLAN-08/plan.ncl#L19) — Mentioned
- **pytest** · [W8 · lecture](../plans/plan/PLAN-08/plan.ncl#L19) — Demonstrated

## Week 9

[Weekly evidence](../plans/plan/PLAN-09/evidence.md)

Incomplete coverage · Assumed, Individual practical, Practised

- **Browser** · [W9 · lecture](../plans/plan/PLAN-09/plan.ncl#L21) — Mentioned
- **OpenObserve** · [W9 · lecture](../plans/plan/PLAN-09/plan.ncl#L21) — Demonstrated

## Week 10

[Weekly evidence](../plans/plan/PLAN-10/evidence.md)

Incomplete coverage · Assumed, Individual practical, Practised

Quiz target mapping needs review.

- **Git** · [W10 · lecture](../plans/plan/PLAN-10/plan.ncl#L19) — Mentioned
- **Docker Compose** · [W10 · lecture](../plans/plan/PLAN-10/plan.ncl#L19) — Mentioned
- **psql** · [W10 · lecture](../plans/plan/PLAN-10/plan.ncl#L19) — Mentioned
- **OpenObserve** · [W10 · lecture](../plans/plan/PLAN-10/plan.ncl#L19) — Mentioned

## Week 11

[Weekly evidence](../plans/plan/PLAN-11/evidence.md)

Incomplete coverage · Assumed, Demonstrated, Individual practical, Mentioned, Practised, Quiz
