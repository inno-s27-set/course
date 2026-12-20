---
id: TASK-6
title: Draft Debugging Gym product requirements
status: Done
assignee:
  - '@codex'
created_date: '2026-12-17T17:58:37Z'
updated_date: '2026-12-20T15:29:10Z'
labels: []
dependencies: []
ordinal: 6000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reconcile the original product records and meeting evidence into a smaller Python Gym specification in debugging-gym/docs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Functional and quality records include testable criteria and source references.
- [x] #2 The draft separates product scope from architecture decisions.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Review team records and resolve scope with the instructor. Draft the shared exercise contract, quality scenarios and proposed architecture in the Gym repository. Check links and examples before review.

Document a proposed first-release dependency restriction, runtime storage and classroom reliability checks. Keep agreed requirements intact pending review.

Apply approved standard-library-only scope across FRs and QRs. Document VM closure delivery separately as a proposal and verify links and offline unittest setup.

Record the preference for bundled Gym service images, the portable Compose workflow and an offline startup check. Keep service selection and topology open.

Record every student VM as a required Gym deployment target, add a classroom readiness scenario and flag the unresolved trust boundary for course assignments.

Apply the selected independent-instance model to role boundaries, local verification, results, deployment checks and handoff. Preserve existing role workflows and separate assessment.

Record empty startup and optional seeding. Reconcile the bundled image proposal with accepted C001 source deployment and the proposed ./lab deploy workflow.

Confirm automatic first-deploy initialization per lab and check retry, repair and lab-switch behavior separately from optional sample data.

Specify transactional first-deploy initialization, pre-commit rollback and safe retry after a lost commit acknowledgement. Verify links and criteria.

Record PostgreSQL queue storage in ADR-004. Cover atomic acceptance and restart behavior, align deployment and handoff, and check links and IDs.

Apply the one-active-check-per-VM decision across attempts and retries. Check queue eligibility, timing and duplicate handling against FR-013 and update the handoff.

Record immediate retry priority and its boundary cases. Write project context and a source-linked constraint register, then refresh the handoff with the next interview question and verify consistency.

Record ordinary unittest interactions, distinguish future review from containment, and verify documentation links and criteria. Leave hidden-test access open.

Record shared execution for SET and propose bounded result collection and publication checks for public labels. Verify links and criteria.

Apply confirmed free-text label review to publication and pinned feedback. Verify links, anchors and criterion IDs.

Apply the agreed missing or invalid report outcome to verification and queue rules. Check timeout precedence, links and criterion IDs.

Record hidden failure categories and check unittest behavior, links and criterion IDs.

Record reported skips separately from missing results, check author validation and exercise unittest skip handling.

Record confirmed memory termination, align missing-report and export rules, then check links and criterion IDs.

Align server validation and verification under one course-wide memory limit and specify measurements for selecting its value.

Apply shared per-VM concurrency across server validation and submission checks. Cover both arrival orders and retries, leaving scheduling between validation runs open.

Keep publication runs together until success or validation failure. Verify queue and validation criteria, links and IDs.

Record arrival order across ordinary publication and submission requests. Check both orderings and keep retry precedence over publication open.

Review active constraints against all 20 FRs and existing ADRs. Reclassify duplicate records with stable links, narrow mixed constraints, preserve agreed scope and verify references and criteria.

Consolidate instructor inspection around observable Gym behavior. Delegate ordinary code viewer interactions to the library, evaluate Monaco in a proposed ADR and verify references and examples.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Drafted the shared Python exercise contract in debugging-gym/docs. Product scope remains open. Team FR-003 and FR-004 refer to a removed example, so the draft uses a distinct-student count with a plausible incomplete repair.

Confirmed a functional assignment workflow and queued background verification in fresh containers. Added FR-003 and checked draft links against the local source snapshot. Test visibility and retry policy remain open.

Confirmed visible practice tests and both suites on the worker. Checked all four cases against starter, adjacent-only repair and reference in Python. Hidden failure feedback remains open.

One exercise per assignment confirmed. Workspace technology under review. Original app/v2/ide/Dockerfile and core/runtime.py configure a container-local Python environment for code-server.

Added FR-004 for assisted VS Code delivery. Proposed direct download to the workspace host and reuse of saved edits. Checked file links.

Recorded Gym-authored initial Git commit in FR-004 and submission of saved files independent of Git state in FR-005. Verified file link targets. Save prompt and file selection remain proposed.

Confirmed teacher authoring in VS Code. FR-006 covers template creation, local validation and publication. Proposed requiring a visible failure in QR-01. Verified draft links and source anchors.

FR-007 records immutable revisions, including first downloads after republication, existing work, queued attempts and later submissions. Checked cross-references.

FR-008 records private and public exercise visibility and separates practice from assignment access. Public revision selection proposed. Verified links.

FR-009 adds verified practice and private attempt history. Updated FR-003 and FR-005 to cover both contexts. Checked links and anchors.

Recorded hidden-test counts and descriptive names for practice and assignments, and server-enforced teacher-only publication for private and public revisions. Student generation remains open. Checked links.

FR-010 records external generation, manual creation and shared local validation. Checked links and anchors. No AI provider integration or student publication.

FR-011 specifies multi-module Python projects, locked dependencies and separate project environments. A shared Nix shell remains proposed. Checked links and local uv sync --locked option.

FR-012 records src/ snapshots and proposes inclusive per-file, aggregate and file-count limits with boundary cases. Checked file links and byte conversions.

FR-013 records unlimited attempts with a short cooldown. Proposed 10-second and pending-check limits, with concurrency and boundary criteria. Checked links.

FR-014 records soft deadlines and per-attempt server acceptance times. Checked links and UTC equivalence of the deadline examples.

FR-015 records external grading and CSV export. Proposed one row per accepted assignment attempt, excluding personal practice. Verified links.

FR-016 records email-free registration, reusable group codes, teacher membership controls and CLI password reset. FR-015 distinguishes Gym account IDs from verified identities. Checked links.

FR-017 records CLI-only administration and teacher web responsibilities. Session revocation and history retention proposed. Verified links.

Session handoff saved in debugging-gym/handoff.md. Resume with the open VS Code authentication question. Verified local handoff links, parent source paths and 17 functional records.

FR-018 records browser authorization for VS Code independently of workspace location. Pairing codes and session controls remain proposed. Updated index, FR-017 and handoff. Verified local Markdown link targets.

FR-016 AC-06 and AC-07 cover existing students joining additional groups directly with active codes and preserving memberships on failure. Updated index and handoff. Local link targets verified. Rejoining after removal remains open.

FR-016 AC-08 and AC-09 require explicit teacher permission for a removed account to rejoin, including after code rotation. Updated index and handoff and checked local link targets.

Removed public exercises and standalone server verification. FR-008 and FR-009 now cover assignment access and per-assignment history. Aligned publication, upload, verification, export, index and handoff. Local creation and validation remain available. Cross-assignment cooldown remains proposed. Checked local links and anchors, index coverage and criterion IDs for 18 FRs.

FR-014 records optional deadlines and acceptance timestamps without lateness for undated assignments. FR-015 proposes a blank lateness field in that case. Updated index and handoff. Checked local links and anchors.

FR-019 records one group per assignment with reuse of published revisions and separate deadlines, attempts and exports. Updated FR-007, index and handoff. Verified all 19 FR index entries, criterion IDs and local link targets and anchors. Assignment creation interface remains open.

Confirmed web-only assignment creation. FR-019 AC-05 separates publication in VS Code from assignment creation in the web app. Updated FR-006, index and handoff. Checked local links and anchors.

FR-013 applies submission limits per student and assignment across clients. AC-04 and AC-05 cover reuse of the same revision and separate students. Updated index and handoff and checked local links and anchors. Duration and pending check count remain proposed.

FR-013 confirms one pending check per student and assignment. AC-01 and AC-02 cover both orders of cooldown expiry and verification completion, independent of the proposed 10 seconds. Updated index and handoff. Checked local links and anchors.

Confirmed 10 seconds from server acceptance in FR-013. AC-01 covers rejection at 9 seconds and acceptance at 10 after a fast check. AC-02 covers a check still pending at 12 seconds. Updated index and handoff. Checked local links and anchors.

FR-003 AC-08 and AC-09 cover one automatic worker crash retry and a terminal verification error on a second crash. Preserved attempt identity, snapshot, revision, deadline status and cooldown. Updated FR-013, proposed CSV behavior in FR-015, index and handoff. Checked local links, anchors and criterion IDs.

FR-003 AC-10 and AC-11 distinguish a final Timed out result without retry from queue delay. Updated proposed CSV behavior in FR-015, index and handoff. Local links, anchors and criterion IDs checked. Execution limit scope and duration remain open.

FR-003 AC-12 confirms one execution limit across the visible and hidden suites, with no per-test limit. Updated index and handoff. Checked local links, anchors and criterion IDs. Duration remains open.

Confirmed 10 seconds for both suites together from the start of execution. FR-003 AC-11 and AC-12 distinguish queue delay from execution and cover the combined limit. Updated index and handoff. Checked local links, anchors and criterion IDs.

FR-003 AC-13 through AC-15 cover concurrent duplicate deliveries, duplicates during crash recovery and delivery after completion. Duplicates preserve the crash retry and recorded result. Updated index and handoff. Checked local links, anchors and criterion IDs.

FR-003 AC-04 and AC-16 confirm one shared retry for container startup failures and worker crashes, including both mixed failure orders. Updated FR-013, FR-015, index and handoff. Verified local links, anchors and criterion IDs.

FR-003 AC-17 and AC-18 specify a brief failure category and reportable reference ID without exposing logs or hidden-test details. Linked FR-011 environment errors and updated index and handoff. Checked links, anchors and criterion IDs.

Confirmed offline execution with dependencies prepared before submitted code runs in FR-003 and FR-011. Added QR-02 with controlled connectivity checks and missing-package behavior. Updated index and handoff. Checked links, anchors and criterion IDs. No implementation exists to run isolation checks.

FR-006 and FR-011 record server preparation at publication and reuse by immutable revision. Aligned FR-003, QR-02, index and handoff. Proposed blocking publication on preparation failure. Verified local links, anchors and criterion IDs.

Confirmed publication stops without a revision or server draft when dependency preparation fails. FR-006 AC-07 and AC-08 cover existing assignments and retry from unchanged local files. Updated FR-011, index and handoff. Verified local links, anchors and criterion IDs.

FR-006 AC-09 through AC-11 require server validation of both suites on the uploaded starter and reference before publication, including direct API requests. Updated QR-01, index and handoff. Checked links, anchors and criterion IDs. Repeat count remains proposed.

FR-006 and QR-01 require two consistent server runs per implementation before publication. Added inconsistent reference and equal-count but different starter failure cases. Updated index and handoff. Verified local links, anchors and criterion IDs. Local run count remains open.

FR-010 AC-05 and AC-06 require two consistent local authoring runs per implementation, matching server validation. Aligned FR-006, QR-01, index and handoff. Student repair checks remain visible-only. Verified local links, anchors and criterion IDs.

FR-006, FR-010 and QR-01 require at least one visible starter failure locally and at publication. Added a hidden-only rejection scenario and proposed integrated terminal output in FR-004. Updated index and handoff. Checked local links, anchors and criterion IDs.

Confirmed integrated terminal only for local assignment test commands and results in FR-004 AC-07. Git commands retain their output channel. Updated index and handoff. Checked links, anchors and criterion IDs.

Refreshed debugging-gym/handoff.md with the unanswered environment packaging question and all three options. Separated agreed behavior from proposals and remaining isolation work. Verified 14 handoff links, record counts, parent source paths and original product revision 9bcba36.

Proposed ADR-002 for a prebuilt shared runtime and standard-library-only exercises. Added storage, recovery and classroom checks to the proposal, updated index and handoff. Verified 135 local links and anchors. No build, load test or VM trial performed. FR-011 remains unchanged pending scope approval.

Confirmed standard-library-only multi-module exercises with unittest. Updated FR-003/004/006/007/008/010/011, both QRs, index and handoff. ADR-002 proposes bundling archives via the worker NixOS closure and loading missing images offline. Checked 136 local links and anchors, duplicate AC IDs and a Python 3.13 multi-module starter failure and repair in a pip-free venv. No VM or Docker startup trial.

ADR-003 records the preference for bundled service images and proposes portable Compose startup with no runtime pulls or builds. Updated index and handoff. Checked 141 local links and anchors. No deployment exists to test. Which services students run locally remains open.

Every student VM runs the Gym. Added QR-03 for classroom startup, independent instances and resource measurements. Updated ADR-003, index and handoff. Verified 150 local links and anchors. VM trials remain unrun. Official verification and class records need a decision because students control their VMs.

Confirmed independent educational instances with local roles, verification and exports. Assessment stays separate. Updated index, FR-003/015/017, QR-03, ADR-002/003 and handoff. Added two-VM checks for independent results and exports. Checked local links, anchors and criterion IDs. VM tests await implementation. First-launch contents remain open.

FR-020 confirms empty startup and optional seeding. Found ./lab deploy in design/topics/integration.md. Aligned ADR-003 and QR-03 with C001 source builds, distinguishing bundled dependencies and optional samples from lab fixtures. Updated index and handoff. Verified 173 local links and anchors, FR index coverage and unique criterion IDs. Commands remain design examples.

FR-020 AC-05 through AC-07 confirm required records load automatically once per lab, survive retries and updates, and stay separate across labs. Updated ADR-003, QR-03, index and handoff. Verified 175 local links and anchors and unique criterion IDs. No deployment script exists to run. Interrupted initialization recovery remains open.

FR-020 AC-08/09 confirm transactional initialization and safe retry before and after commit. Updated ADR-003, QR-03 QRT-04, index and handoff. Checked 178 local links and anchors and unique criterion IDs. No deployed application to exercise interruption tests.

ADR-004 records PostgreSQL for the local verification queue. FR-003 AC-20 and AC-21 cover restarts and rolled-back acceptance. Aligned ADR-003, index and handoff. Verified 189 local links and anchors and unique criterion IDs. Runtime checks await implementation. Concurrency remains open.

FR-003 AC-22 and AC-23 confirm one active submission check per VM across accounts, assignments and retries. Updated ADR-004, index and handoff. Checked FR-013 timing and eligibility, 192 local links and anchors and unique criterion IDs. Runtime checks await implementation. Retry priority remains open.

Confirmed immediate retry priority in FR-003 AC-24 and ADR-004. Added debugging-gym/docs/context.md and constraints.md with 11 stable IDs and source links. Updated docs/README.md and handoff.md for the next interview on hidden tests and submitted code. Verified 223 local links and anchors, index coverage of 20 FRs, 3 QRs and 4 ADRs, and unique constraint and criterion IDs. Documentation only. No implementation or VM tests.

Confirmed ordinary unittest interactions including stateful objects, exceptions and temporary files. Updated FR-011 AC-07/08, CON-004, index, ADR-002 and handoff. Post-deadline LLM or linter review remains a future idea and cannot prevent escape. Checked 227 local links including anchors and unique criterion IDs per record. No Gym implementation to test. Hidden-test access remains open.

Confirmed shared interpreter for SET in CON-012, FR-003 and ADR-005. Proposed bounded outcomes and teacher review of pinned labels. Updated FR-006, ADR-002, index and handoff. Checked 235 relative links including anchors and unique criterion IDs per document. Container transport remains unimplemented. Label review policy is open.

Confirmed free-text hidden labels with automatic warnings and mandatory teacher confirmation in FR-006 AC-13/14, FR-007, FR-003, CON-013 and ADR-005. Updated index and handoff. Checked 240 local links including anchors and unique criterion IDs per document. No implementation to test. Invalid report handling remains open.

Confirmed early exit without a usable report yields Verification error with reference ID, no counts and no retry. Timeout takes precedence. Updated FR-003 AC-27/28, CON-014, ADR-004/005, index and handoff. Checked 245 local links including anchors and unique criterion IDs per record. No implementation to exercise. Exception feedback remains open.

Confirmed hidden assertion failure and unexpected exception feedback without raw diagnostics. Updated FR-003 AC-29, CON-015, ADR-005, index and handoff. Verified 250 links including anchors and unique criterion IDs per document. A local unittest trial distinguished expected exceptions, assertion failures and unexpected exceptions. No container implementation to test. Submission skip handling remains open.

Confirmed submission skips count in the total and prevent a pass. Show Skipped without the reason. Updated FR-003 AC-30, ADR-005, CON-016, index and handoff. QR-01 still rejects skips for authors. Verified 256 local links including anchors and unique criterion IDs per record. A local unittest trial emitted PPPS for three passes and a skip. No Gym runtime to test. Memory-limit feedback remains open.

Confirmed Memory limit exceeded only for independently verified container memory termination, with no counts or retry. Updated FR-003 AC-31/32, proposed FR-015 export, ADR-005, CON-014/017, index and handoff. Verified 264 relative links including anchors and unique criterion IDs per document. No worker implementation for runtime checks. Budget scope and size remain open.

Confirmed one course-wide memory limit per server validation run, submission check and retry. Updated FR-003/006, QR-01/03, ADR-005, CON-018, index and handoff. Verified 274 links including anchors and unique criterion IDs per document. Numeric limit awaits VM measurements. Overlap of publication checks and submissions remains open.

Confirmed one server-side check per VM across publication validation, submissions and retries. Local validation remains independent. Updated FR-003 AC-33, FR-006 AC-17, CON-010, ADR-004, index and handoff. Verified 280 local links including anchors and unique criterion IDs per document. No implementation to test concurrency. Interleaving between publication runs remains open.

Confirmed uninterrupted publication validation until four successful runs or early failure. Expected starter failures allow validation to continue. Updated FR-006 AC-18/19, FR-003 AC-33, CON-010, ADR-004, index and handoff. Verified 286 local links including anchors and unique criterion IDs per document. Runtime scheduling remains untested. Ordering of pending publication and submission requests remains open.

Confirmed FIFO by queue entry for ordinary submissions and publications. Updated FR-003 AC-34, FR-006 AC-20, ADR-004, CON-019, index and handoff. Checked 296 local links including anchors and unique criterion IDs per document. Runtime scheduling remains untested. Retry priority relative to a waiting publication remains open.

Refreshed debugging-gym/handoff.md for resumption. FIFO is confirmed for ordinary requests. Priority of a submission retry versus a waiting publication was asked and remains unanswered. Checked 297 local links including anchors and unique criterion IDs per document.

Confirmed that the single submission infrastructure retry precedes all waiting publications and submissions after the failed run stops. Arrival order resumes even after retry failure. Updated FR-003 AC-35, FR-006 AC-21, CON-010/019, ADR-004, indexes and handoff. Checked 353 local Markdown link occurrences including anchors, unique criterion IDs per document and git diff --check. No runtime queue implementation to exercise. Next interview batch covers publication recovery after disconnects, restarts and infrastructure failures.

Confirmed publication recovery 1A/2A/3A. Continue after VS Code disconnect and expose the outcome on reconnect. Preserve queued files and position across VM restart. Fail interrupted validation or container startup without automatic retry. Updated FR-006 AC-22–24, CON-020, ADR-004, indexes and handoff. Verified 368 local link occurrences including anchors, unique criterion IDs per document and git diff --check. No running Gym to test recovery. Next batch covers unsaved changes, upload limits and empty snapshots.

Confirmed Save and submit or Cancel, inclusive 256 KiB/file, 1 MiB total and 1–100 eligible Python files. Updated FR-005/012, CON-021, indexes, ADR-004 and handoff. Ten maximum-size attempts per learner across 300 independent VMs total 2.93 GiB of raw source. Retention after final results and access to retained files remain open. Checked 381 local links including anchors, criterion ID uniqueness and git diff --check. No runtime upload or storage tests available.

Recorded first-release retention of every accepted submission by attempt ID, superseding deletion and latest-only options. Updated FR-003/009/015, CON-022–024, indexes, ADR-004 and handoff. Added capacity estimates, optional lossless compression and file deduplication, and separated future review selection from storage. Checked 399 local link occurrences including anchors, unique criterion IDs, capacity arithmetic and git diff --check. No implementation to test storage. Teacher and student access and automated review scope remain open.

Confirmed assigning teachers can inspect all attempts for their assignments, students can retrieve their own submissions, and automated linter/LLM review remains future work. Updated FR-009/015, CON-024, ADR-004, index and handoff. Added access checks for different teachers using the same revision and signed-out requests. Verified 410 local link occurrences including anchors, unique criterion IDs and git diff --check. Runtime access checks remain untested. Next batch covers deadline equality and CSV exports.

Confirmed acceptance at the deadline is on time, one CSV row per accepted attempt, and current status with blank counts for pending work. Clarified existing FR-015 scope of one local assignment across its group. No separate per-student export agreed. Updated FR-014/015, index and handoff. Verified 413 local links including anchors, unique criterion IDs and git diff --check. Export behavior remains unimplemented.

Confirmed temporary pairing code approval in the browser, concurrent independent VS Code installations and individual session revocation from the web app. Updated FR-018, CON-025, indexes and handoff. Verified 425 local link occurrences including anchors, unique criterion IDs and git diff --check. No implementation to test sign-in. Next batch covers local sign-out, password resets and deactivation.

Confirmed VS Code sign-out affects only the current installation, password reset invalidates all existing sessions, and deactivation additionally blocks sign-in. Updated FR-017/018, CON-025, index and handoff. Separated the proposed teacher access after deactivation into FR-017 AC-05. Verified 433 local link occurrences including anchors, unique criterion IDs and git diff --check. No runtime session tests available. Next batch covers student deactivation and reactivation.

Confirmed teacher access to historical submissions and results during student deactivation, CLI reactivation with fresh sign-in, and restoration of remaining group access while respecting teacher removals. Updated FR-017 AC-05–07, FR-015, CON-024/025, index and handoff. Verified 441 local link occurrences including anchors, unique criterion IDs and git diff --check. No runtime account tests available. Next batch covers pairing code lifetime and fallback behavior.

Confirmed five-minute pairing code expiry, a manual link to the same request if browser launch fails and user-initiated replacement after expiry. Updated FR-018 AC-03/07, CON-025, index and handoff. Verified 447 local link occurrences including anchors, unique criterion IDs and git diff --check. No runtime sign-in tests available. Next batch covers assignment CSV fields.

Confirmed ten assignment CSV fields including both account ID and username, assignment and revision IDs, and six attempt details. Updated FR-015, QR-003, index and handoff. Verified 451 local link occurrences including anchors, unique criterion IDs, ten fields, example starter 2/4 and repair 4/4, and git diff --check. No implemented CSV exporter to run. Next batch covers optional sample data.

Confirmed ./lab seed creates the teacher, enrolled student, group and assigned counting exercise. Repeat runs preserve work. A manual username conflict creates no records and changes nothing. Updated FR-020 AC-02–04, CON-008, ADR-003, index and handoff. Verified 453 local link occurrences including anchors, unique criterion IDs and git diff --check. No seed implementation to run. Next batch covers sample passwords and interrupted setup.

Confirmed separate random sample passwords displayed once after commit, recovery via existing CLI reset and full rollback on interrupted setup before commit. Updated FR-020 AC-10–12, CON-008, ADR-003, index and handoff. Checked 462 local links including anchors, unique criterion IDs and git diff --check. No seed implementation to test. Next batch covers verification status labels.

Confirmed Queued, Checking, Retrying, Passed and Failed alongside the three existing final labels across the web app, VS Code and CSV. Retrying covers scheduling through execution on the original attempt. Updated FR-003/015, ADR-004, indexes and handoff. Verified 467 local links including anchors, unique criterion IDs and git diff --check. Runtime transitions remain untested. Next batch covers automatic updates, notifications and reconnecting.

Confirmed automatic updates through the final result, a VS Code completion notification linking to the correct attempt while editing another file and automatic status lookup after reconnecting with a known attempt ID. Updated FR-003 AC-40, FR-005 AC-05/06, ADR-004, index and handoff. Verified 474 local links including anchors, unique criterion IDs and git diff --check. Runtime behavior remains untested. Next batch covers lost responses before receipt of the attempt ID.

Batch 15 confirmed automatic lookup after a lost submission response and an explicit student choice to submit again only after confirmed nonacceptance. FR-005 AC-07–09 distinguish unknown outcomes. ADR-004 proposes a request ID. Gym commit 219ee10 includes debugging-gym/handoff.md for the next session. Suggested batch 16 covers pairing cancellation and approval. No interview question is pending. Checked 483 local links including anchors, unique criterion IDs and staged whitespace. Runtime behavior remains untested.

Reviewed 23 active constraints and 20 FRs. Kept 11 course and environment constraints, redirected ten behavior records to existing requirements and two design records to ADR-004/005. Preserved old IDs and updated the handoff and storage assumption. Verified 513 local links and anchors, all 25 constraint IDs, unchanged FR acceptance criteria, unique criterion IDs and git diff --check. Documentation only. No product decisions changed.

Removed ten draft constraint redirects and links from the register and constraint records to individual FRs. Kept the remaining IDs stable, including both architecture redirects. The Gym docs and handoff contain no references to the deleted IDs. Checked local file targets and git diff --check. Requirements are unchanged.

Removed the remaining draft redirects (CON-010 and CON-012) and superseded retention records (CON-022 and CON-023). The register now lists only the 11 active constraints, with stable IDs. Verified table and file agreement, local link targets, no stale constraint references in the Gym docs or handoff, and git diff --check.

Restored an empty Inactive table consistent with the other registers and documented how to retire constraints. All 11 active rows remain. git diff --check passed.

Batch 16 confirmed immediate invalidation on cancellation or decline, one use by the initiating installation and periodic outbound approval checks for Remote-SSH. Updated FR-018 AC-02/08/09, indexes, ADR-006 and local Gym handoff. The credential format remains open. Nix formatting, offline Lychee (554 successful, 11 excluded), 65 handoff links, criterion ID uniqueness and git diff --check passed. No sign-in implementation to exercise. Batch 17 covers hidden-test label warnings.

Batch 17 confirmed phrase highlights with reasons and automatic warning updates after edits. FR-026 AC-03/04 show two warnings clearing independently while confirmation stays mandatory. Updated the requirements index and local handoff. Formatting, offline Lychee (557 successful, 11 excluded), 66 handoff links, unique criterion IDs and whitespace checks passed. No running extension to test. Batch 18 covers example detection rules.

Revised batch 18 supersedes batch 17 and earlier automated label warnings. Teachers judge possible disclosures using a reminder above the complete preview and must explicitly confirm review. Removed automated detection from FR-026, FR-006, ADR-005, the index and local handoff. Formatting, offline Lychee (554 successful, 11 excluded), handoff anchors, unique criterion IDs and whitespace checks passed. No implementation to test. Next decision covers retention of raw submission output.

Batch 19 confirmed discarding raw submission output, runtime names and diagnostics even from operator logs. FR-022 AC-02 is accepted. ADR-005 retains the proposed transport separately. Updated indexes and local handoff. Nix formatting, offline Lychee (556 successful, 11 excluded), handoff links, unique criterion IDs and whitespace checks passed. Runtime retention remains untested. Batch 20 covers local visible tests.

Batch 20 confirmed full local output by default and success only when every expected visible test runs and passes. Updated FR-001/002, both indexes and handoff. FR-002 AC-04/05 cover skipped and missing tests. Whitespace check passed. Instructor requested formatting at session end, so Nix formatting and full link checks are deferred. Next question covers unsaved solution edits before local checks.

Revised batch 21 confirmed automatic saving of modified solution files for the current assignment before extension-initiated visible tests. FR-004 AC-08 covers multiple files. Manual commands and submission prompts are unchanged. Updated index and handoff. Whitespace check passed. Formatting and full link checks deferred to session end.

Batch 22 extends automatic saving to edited visible tests in the current assignment. FR-004 AC-09 checks that a revised assertion runs immediately. Updated index and handoff. Server verification still uses published tests. Whitespace check passed. Formatting and full link checks remain deferred to session end.

Batch 23 confirmed all discovered student tests count locally. FR-002 AC-06/07 cover a new counterexample and a missing supplied test masked by an extra passing test. Updated index and handoff. Workspace auto-save remains a suggestion. Whitespace check passed. Formatting and full link checks deferred to session end.

Batch 24 chose Python-only afterDelay auto-save at 1000 ms in downloaded exercises. FR-004 AC-10, index and handoff updated. Save-before-run still applies during the delay and submission prompts for remaining edits. Checked the JSON example, criterion IDs and whitespace. Runtime untested. Full formatting and link checks deferred to session end.

Batch 25 confirmed pausing setup and offering Retry when Git is unavailable or the starter commit fails. FR-004 AC-11 requires exactly one starter commit after recovery. Updated index and handoff. Criterion IDs and whitespace checked. Runtime untested. Formatting and full link checks deferred to session end.

Batch 26 confirmed automatic sibling folder creation on conflicts, displaying its path and reusing that working copy. FR-004 AC-12 checks two occupied names and reopening after an edit. Updated index and handoff. Criterion IDs and whitespace checked. Formatting and full link checks deferred to session end.

Batch 27 confirmed student choice between locating an existing working copy and downloading the assigned starter again. FR-004 AC-13/14 cover preserving the moved copy and waiting before downloading. Updated index and handoff. Criterion IDs and whitespace checked. Formatting and full link checks deferred to session end.

Batch 28 confirmed rejecting a different assignment’s working folder even for matching revisions. FR-004 AC-15 covers the explanation, unchanged files and links, and another selection. Updated index and handoff. Criterion IDs and whitespace checked. Formatting and full link checks deferred to session end.

Batch 29 confirmed rejecting a folder whose assignment cannot be identified, preserving it and offering another selection or a fresh download. Updated FR-004 AC-16, index and handoff. Criterion IDs and whitespace checked. Formatting and full link checks deferred to session end.

Batch 30 confirmed no local queue or automatic upload for a known unsent request. FR-030 AC-06 requires the student to submit after reconnecting. Uncertain outcomes retain automatic lookup. Updated index and handoff. Criterion IDs and whitespace checked. Formatting and full link checks deferred to session end.

Batch 31 confirmed automatic recovery of tracked attempts by known ID when the student reopens an assignment after restarting VS Code. FR-030 AC-07 covers completed and pending attempts together without resubmission. Updated index and handoff. Criterion IDs and whitespace checked. Formatting and full link checks deferred to session end.

Gym commit 683c322 records batches 16–32. FR-030 AC-08 confirms automatic lookup after reopening before receipt of an attempt ID. ADR-004 keeps persistent request IDs proposed. Updated the Git-ignored local handoff with suggested batch 33 on inconclusive lookups. No question pending. End-of-session formatting, offline Lychee (563 successful, 12 excluded), 81 handoff links, criterion ID uniqueness, workspace JSON and staged whitespace passed. No runtime implementation available.

Batch 33 confirmed automatic spaced lookups for the same unresolved submission while the assignment is open with authenticated access. FR-030 AC-09 covers both outcomes without automatic uploads. Updated index and handoff. Criterion IDs and whitespace passed. Formatting and full link checks deferred to session end.

Batch 34 confirmed that VS Code warns the student that an unresolved submission may count and allows a separate new submission. FR-030 AC-10 preserves server limits and independent recovery. Updated index and handoff. Criterion IDs, relevant FR anchors and whitespace passed. Formatting and full link checks deferred to session end.

Batch 35 confirmed one combined warning and save prompt (FR-005 AC-03), separately timestamped unresolved submissions and no retry prompt for an older unaccepted submission after newer acceptance (FR-030 AC-11 and AC-12). Updated index and handoff. Criterion IDs, affected AC and behavior links and whitespace passed. Full formatting and offline link check deferred to session end.

Added debugging-gym/docs/glossary.md and linked it from the main and functional requirements indexes and handoff. Explains the assignment, revision and working copy relationship, submission acceptance and retries. Window policy remains open. Glossary links, anchors and whitespace checked. Full formatting and offline link checks reserved for session end.

Gym commit 05ab949 records batches 33–35 and the 17-term glossary. Nix formatting passed, offline Lychee reported 600 successful checks and 12 exclusions, and all 88 handoff links passed. Batch 36 on VS Code windows remains open.

Batch 36 confirmed one assignment folder per VS Code window, opening a different assignment in a new window and focusing an existing working copy to avoid duplicate sessions. Updated FR-004 AC-17 and AC-18, index and local handoff. Criterion IDs, index and handoff links and whitespace passed. Formatting and full offline link checks deferred to session end.

Batch 37 confirmed a single assignment for Gym commands, an immediate sidebar notice and opening a selected assignment separately while preserving the combined workspace. FR-004 AC-19 and AC-20 clarify that only a dedicated window qualifies for reuse. Updated index and handoff. Criterion IDs, affected links and whitespace passed. Full formatting and offline link checks deferred to session end.

Batch 38 confirmed Save and open or Cancel before switching windows during recovery. Save only the selected assignment’s modified solution and visible test files. Explain save failures and stay in the combined workspace. Updated FR-004 AC-20 through AC-23, index and handoff. Criterion IDs, affected links and whitespace passed. Full formatting and offline link checks deferred to session end.

Batch 39 confirmed pausing before any recovery saves when two windows have conflicting unsaved edits, identifying affected files, offering to focus the separate window and requiring explicit retry. Updated FR-004 AC-24 and AC-25, index and handoff. Criterion IDs, affected links and whitespace passed. Cross-window detection remains unverified. Full formatting and offline link checks deferred to session end.

Batch 40 confirmed Retry setup in place after environment creation or interpreter selection fails (FR-011 AC-09 and AC-10). Gym requires successful setup for local tests (FR-004 AC-26). Submission remains independent (FR-005 AC-10, preserving the moved AC-05 through AC-09). Updated index and handoff. Criterion IDs, affected links and whitespace passed. Full formatting and offline link checks deferred to session end.

Batch 41 confirmed per-file save errors and Retry saves and run tests for all currently modified solution and visible test files, including edits made during recovery. Updated FR-004 AC-27 and AC-28, index and handoff. Criterion IDs, affected links and whitespace passed. Full formatting and offline link checks deferred to session end.

Batch 42 confirmed focusing an active local run, Stop tests and retained partial terminal output marked stopped. Updated FR-004 AC-29 and AC-30, index and handoff. VS Code documents TaskExecution.terminate and process end events. The task approach remains a proposal pending local Linux and Remote-SSH trials. Criterion IDs, affected local links and whitespace passed. Full formatting and offline link checks deferred to session end.

Batch 43 confirmed dedicated terminal reuse per assignment, separators preserving completed and stopped output, and a fresh terminal after closure. Updated FR-004 AC-31 and AC-32, index and handoff. Compatibility with manual reruns in that terminal (AC-07) still needs a prototype. Criterion IDs, affected local links and whitespace passed. Full formatting and offline link checks deferred to session end.

Batch 44 confirmed focusing a terminal busy with a manual command, limiting Stop tests to Gym runs and waiting for an explicit new request. Updated FR-004 AC-33 and AC-34, index and handoff. VS Code terminal command events require shell integration. Detection remains unverified. Criterion IDs, affected local links and whitespace passed. Full formatting and offline link checks deferred to session end.

Batch 45 confirmed pausing on unknown terminal activity, offering a fresh terminal without disturbing the original and showing the command for manual execution if uncertainty persists. Updated FR-004 AC-35 and AC-36, index and handoff. Criterion IDs, affected local links and whitespace passed. Full formatting and offline link checks deferred to session end.

Batch 46 Q1 confirmed C. FR-004 AC-37 requires a supplied .vscode/launch.json and instructions for native Run and Debug so students practice the standard workflow without writing configuration. Updated index and handoff. Test selection and saving before debugging remain open. Criterion IDs, affected local links and whitespace passed. Formatting and full offline link checks deferred to session end.

Batch 46 Q2–3 confirmed debugging one visible test or the full suite using the same setup and automatic saves as Run visible tests (FR-004 AC-38 through AC-40). Added unverified ASM-003 for teacher-supplied code running with student permissions, including discovery, and linked FR-004, FR-006, indexes and handoff. Publication checks cannot establish safety. Server isolation remains required. Affected local links, criterion IDs and whitespace passed. Full formatting and offline checks deferred to session end.

Batch 47 Q2–3 confirmed publisher and execution host notice before first open and inspection in Restricted Mode (FR-004 AC-41 and AC-42). ASM-003 and context distinguish university instructors from local teacher accounts. Q1 on instructor and student configuration remains open. Affected local links, criterion IDs and whitespace passed. Full formatting and offline checks deferred to session end.

Batch 47 Q1 confirmed C. Gym supplies default settings and launch configurations, instructors can customize them per revision and students retain their local changes on reopen. Server verification ignores local configuration. See FR-004 AC-43, FR-006 AC-25 and FR-007. Gym commit ebd15c6 records batches 36–47. Nix formatting, offline Lychee (641 successful, 14 excluded), 106 local handoff links, criterion IDs, settings JSON and staged whitespace passed. No runtime implementation to exercise. Resume at batch 48 with no pending questions.

Batch 48 Q1 confirmed A. FR-004 AC-44 lets learners restore either VS Code configuration file from the assigned revision through Gym. Updated handoff. Diff preview and backups remain open. Criterion IDs, new handoff target and Gym whitespace passed. Formatting and full offline checks deferred to session end.

Batch 48 Q2 confirmed A. FR-004 AC-45 requires a native VS Code diff preview and explicit Restore. Cancel or close preserves the file. Q3 on backups remains open. Criterion sequence and whitespace passed. Full formatting and offline checks deferred to session end. Local and Remote-SSH trials remain pending.

Batch 48 Q3 confirmed A. FR-004 AC-46 offers an optional backup before replacing the selected file. Nix formatting, offline Lychee (584 successful, 14 excluded), all 109 local handoff links after two anchor fixes, FR-004 criterion sequence and Gym whitespace passed. Backup location and failure handling remain open for batch 49. No runtime implementation to test.

Batch 49 (AA) confirmed Save As with a suggested backup filename and Retry or Cancel after a failed backup. FR-004 AC-47 and AC-48 preserve the original on cancellation or failure. Updated handoff. Criterion sequence, handoff targets and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 50 (AA) confirmed unsaved edits in the preview and backup, with fresh confirmation if contents change before replacement, including during backup or retry. Updated FR-004 AC-49 and AC-50 and handoff. Criterion sequence, local handoff targets and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 51 (AA) confirmed full preview before recreating missing configuration and Retry or Cancel on retrieval failure without default substitution. FR-004 AC-51 and AC-52 preserve unsaved edits. Updated handoff. Criterion sequence, local handoff targets and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 52 (AA) confirmed preservation on write failure with Retry or Cancel and a success notification offering Open file without taking focus. FR-004 AC-53 and AC-54 cover replacement and recreation. Updated handoff. Criterion sequence, local handoff targets and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 53 (AB) confirmed one Restore exercise configuration command in the sidebar assignment menu and Command Palette, with a picker for workspace settings or debug configuration. Updated FR-004 AC-55 and handoff. Criterion sequence, local handoff targets and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 54 (AA) confirmed local recovery copies at download and server fallback for missing or corrupt copies using the assigned revision. FR-004 AC-56 and AC-57 preserve the preview and retrieval failure rules. Updated handoff. Criterion sequence, handoff links and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 55 (AA) confirmed reopening downloaded assignments in the sidebar during a Gym outage and running or debugging visible tests in prepared, trusted workspaces. FR-004 AC-58 and AC-59 assume the workspace host remains reachable. FR-030 AC-06 still applies. Updated handoff. Criterion sequence, affected links and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 56 (AA) confirmed a persistent sidebar outage notice and automatic dismissal and assignment refresh on reconnection. FR-004 AC-60 and AC-61 preserve local work and distinguish FR-030 status checks from uploads. Updated handoff. Criterion sequence, 124 handoff links, 17 FR-004 local links and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 57 (AA) confirmed sidebar Sign in to Gym for invalid sessions without automatic browser sign-in and automatic assignment refresh after the same account signs back in. Updated FR-004 AC-62 and AC-63 and handoff. Criterion sequence, local links and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 58 (AA) confirmed account-specific sidebar listings and keeping the previous workspace open with unsaved edits, an account mismatch notice and submission disabled. FR-004 AC-64 and AC-65 and FR-005 AC-11 cover shared assignment access. Updated handoff. Criterion IDs, local links and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 59 (AA) confirmed separate working copies per account and assignment plus Open my copy for a signed-in account with access. FR-004 AC-66 and AC-67 cover fresh download, separate windows, focus and preserving edits. Folder recovery also checks the account. Updated handoff. Criterion sequence, local links and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Batch 60 (BB) confirmed blocking Gym commands to start tests, debug or restore configuration in another account’s working copy while leaving native VS Code controls available. Updated FR-004 AC-68 and AC-69 and handoff. Criterion sequence, local links and Gym whitespace passed. Full formatting and offline checks deferred to session end.

Gym commit 58cbf42 records batches 48–60 in FR-004 and FR-005. Nix formatting, offline Lychee (596 successful, 14 excluded), all 133 local handoff links, criterion IDs and staged whitespace passed. Runtime trials remain pending. The local handoff resumes with batch 61.

Refreshed the local Gym handoff after the workspace requirements split through 19e96b1. Batch 61 awaits instructor decisions on active local tests and configuration previews when switching accounts (FR-043). No product decision recorded. Nix formatting, criterion numbering, whitespace and 135 local handoff links passed. Offline Lychee reported 666 successful checks, 14 exclusions and zero errors.

Batch 61 (AA) confirmed that active local tests continue in the original terminal and an account switch cancels an unconfirmed restore. FR-043 AC-07 and AC-08 require a fresh preview when the owner returns. Updated the handoff for batch 62. Formatting, criterion numbering, 136 handoff links and whitespace passed. Offline Lychee reported 668 successful checks and 14 exclusions. Runtime behavior remains untested.

Batch 62 (AA) reserves Gym’s Stop tests for the working copy owner and cancels pending save retries on account change. Updated FR-043 AC-09 and AC-10, FR-035, FR-036 and the handoff. Formatting, whitespace, criterion numbering and 137 handoff links passed. Offline Lychee reported 671 successful checks and 14 exclusions. Runtime trials remain pending.

Batch 63 (AA) cancels a pending Save and submit prompt without saving or uploading and cancels pending backup or configuration write retries on account change. Updated FR-043 AC-11 and AC-12, FR-005, FR-040 and the handoff. Criterion numbering, edited links, 138 handoff links and whitespace passed. Full formatting and offline checks deferred to session end.

Batch 64 (AA) pauses account-specific submission tracking and resumes checks automatically when the same account returns with access to the still-open assignment. FR-030 AC-13 and AC-14 cover late responses, original attempt IDs and unconfirmed submissions without re-upload. Updated FR-043 and handoff. Criterion numbering, affected links, 139 handoff links and whitespace passed. Full formatting and offline checks deferred to session end.

Batch 65 (AA) retains paused submission tracking after explicit VS Code sign-out or server rejection of a revoked session. FR-030 AC-15 and AC-16 require automatic recovery for the original account with access to the still-open assignment. Updated FR-018 and the handoff. Criterion numbering, affected links, 140 handoff links and whitespace passed. Formatting and offline Lychee deferred to session end.

Batch 66 (AA) retains paused tracking only for the group that removed the learner. FR-030 AC-17 and AC-18 distinguish permission to rejoin from confirmed restored access and resume original checks automatically for still-open assignments. Updated FR-031 and the handoff. Criterion numbering, 90 local links in edited requirements, 141 handoff links and whitespace passed. Full formatting and offline Lychee deferred to session end.

Batch 67 (AA) preserves open workspaces, unsaved edits and debugging sessions after group removal. FR-031 AC-05 and AC-06 cover the sidebar notice, disabled submission and local checks in the owner’s trusted, prepared workspace. Updated the requirements index and handoff. Criterion numbering, affected links, 142 handoff links and whitespace passed. Formatting and offline Lychee deferred to session end.

Batch 68 (AA) hides closed workspaces for removed groups even during later outages and permits configuration restoration only from intact local recovery copies while access is denied. FR-031 AC-07, FR-041 AC-04 and FR-042 cover sidebar behavior, preservation of files and no server fallback, including retry. Updated handoff. Criterion numbering, edited links, 144 handoff links and whitespace passed. Full formatting and offline Lychee deferred to session end.

Batch 69 (AA) keeps local actions and the access-loss notice when the owner reopens a folder directly. Confirmed access restores submission in place without uploading files. FR-031 AC-08 and AC-09 cover both paths. Clarified AC-03 to distinguish the assignment list from local files. Updated handoff. Criterion numbering, FR-031 links, 145 handoff links and whitespace passed. Formatting and offline Lychee deferred to session end.

Batch 70 (AA) adds Refresh assignments in the Gym sidebar and automatic refresh on VS Code window focus. FR-004 AC-06 and AC-07 cover restored access and newly assigned exercises while preserving work. Updated handoff. Criterion numbering, FR-004 links, 146 handoff links and whitespace passed. Full formatting and offline Lychee deferred to session end.

Batch 71 (AA) records one shared follow-up for window focus and manual refreshes during an active assignment refresh. FR-004 AC-08 and AC-09 cover a delayed response after rejoining and repeated mixed triggers without concurrent requests. Updated handoff. Criterion numbering, 147 handoff links and whitespace passed. Full formatting and offline Lychee deferred to session end.

Batch 72 (AA) keeps the current account’s list visible with continuous progress through a queued refresh. A temporary server error preserves the last confirmed list with a warning and Retry. FR-004 AC-10 and AC-11 cover both cases. Updated the handoff. Criterion numbering, 148 handoff links and whitespace passed. Formatting and offline Lychee deferred to session end.

Batch 73 (AA) distinguishes a first-load failure with Retry from a confirmed empty list with No assignments yet and Refresh assignments. FR-004 AC-12 and AC-13 cover recovery, account separation and subsequent assignments. Updated handoff. Criterion numbering, 149 handoff links and whitespace passed. Formatting and offline Lychee deferred to session end.

Batch 74 (AA) adds group sections and inline deadlines to the VS Code sidebar. FR-004 AC-14 and AC-15 distinguish two assignments of the same revision with different deadlines and working copies. Updated handoff. Criterion numbering, FR-004 links, 150 handoff links and whitespace passed. Full formatting and offline Lychee deferred to session end.

Batch 75 (AA) sets sidebar deadlines in the learner’s desktop time zone with the applicable UTC offset visible. FR-004 AC-16 and AC-17 cover local and Remote-SSH windows and a calendar date change. Verified both examples with Python datetime. Criterion numbering, 151 handoff links and whitespace passed. Updated handoff. Formatting and offline Lychee deferred to session end.

Batch 76 (AA) uses the viewer’s browser time zone and visible offset for deadlines. Instructor entry uses the browser zone with the applicable offset shown before saving. FR-014 AC-06 and FR-019 AC-06 use the same instant, verified with Python datetime. Updated handoff. Criterion numbering, affected links, 153 handoff links and whitespace passed. Formatting and offline Lychee deferred to session end.

Batch 77 (AA) rejects skipped local deadline times and requires a choice between repeated occurrences. FR-019 AC-07 and AC-08 use 2027 Europe/Berlin examples. Python zoneinfo round trips verified zero valid instants in March and two distinct instants in October. Updated handoff. Criterion numbering, 154 handoff links and whitespace passed. Formatting and offline Lychee deferred to session end.

Batch 78 (AA) shows acceptance times in the viewer’s browser or desktop time zone with seconds and the applicable offset. FR-014 AC-07 and AC-08 preserve server lateness and leave CSV rules unchanged. Verified the three displayed timestamps and the exact deadline boundary with Python datetime. Updated handoff. Criterion numbering, 155 handoff links and whitespace passed. Formatting and offline Lychee deferred to session end.

Gym commit 7b9dfaa records batches 61–78. Nix formatting, criterion numbering, 155 local handoff links and staged whitespace passed. Offline Lychee reported 712 successful checks, 14 exclusions and zero errors. Python verified timestamp and clock-change examples. Runtime trials remain pending. The local handoff resumes with batch 79, awaiting decisions on CSV time zone and timestamp format.

Gym commit 2ee628d records batches 79–98. FR-015 and FR-082–083 cover CSV snapshots, formatting and retry access. FR-084–086 cover instructor history, filtering, refresh and empty states. FR-029 specifies read-only inspection and comparison with the assigned starter. Nix formatting, staged whitespace, 86 records’ criterion numbering and 182 local handoff links passed. Offline Lychee reported 1,086 successes, 14 exclusions and zero errors. Runtime trials remain pending. Resume at batch 99 on added and removed files.

Batch 99 (AA) adds FR-029 AC-11 through AC-13 for added and removed solution paths, full file diffs and an empty added file. Criterion numbering and whitespace passed. Resume at batch 100. Formatting and offline Lychee deferred to session end.

Batch 100 (AA) clarifies FR-029 AC-09 and adds AC-14 and AC-15. Explain why submitted contents are unavailable for a removed file and keep diff mode across file selections. Criterion numbering, local links and whitespace passed. Resume at batch 101. Formatting and offline Lychee deferred to session end.

Batch 101 (AA) adds FR-029 AC-16 and AC-17. Label shared paths Modified or Unchanged and show the full unchanged file with a No changes notice. Criterion numbering, local links and whitespace passed. Resume at batch 102. Formatting and offline Lychee deferred to session end.

Batch 102 (AA) adds FR-029 AC-18 and AC-19. Sort changed paths together before unchanged paths and offer Changes only. Criterion numbering, local links and whitespace passed. Resume at batch 103. Formatting and offline Lychee deferred to session end.

Batch 103 (AA) adds FR-029 AC-20 and AC-21. Select the first remaining change when filtering hides the selection. If none remain, show No changes and offer Show all files. Criterion numbering, local links and whitespace passed. Resume at batch 104. Formatting and offline Lychee deferred to session end.

Batch 104 (AA) adds FR-029 AC-22 and AC-23. Keep the selected file whenever it remains visible as Changes only is toggled, including after automatic selection. Criterion numbering, local links and whitespace passed. Resume at batch 105. Formatting and offline Lychee deferred to session end.

Batch 105 (AA) adds FR-029 AC-24 and AC-25. First open shows the assigned starter diff with Changes only off and changed files first. Criterion numbering, local links and whitespace passed. Resume at batch 106. Formatting and offline Lychee deferred to session end.

Batch 106 (AA) adds FR-029 AC-26 and AC-27. Open the first listed path even when removed or when every file is unchanged. Criterion numbering, local links and whitespace passed. Resume at batch 107. Formatting and offline Lychee deferred to session end.

Batch 107 (AA) adds FR-029 AC-28 and AC-29. Restore file, view and filter per attempt on same-tab history return. First opening another attempt uses its own defaults. Criterion numbering, local links and whitespace passed. Resume at batch 108. Formatting and offline Lychee deferred to session end.

Batch 108 (AA) adds FR-029 AC-30 and AC-31. Restore review settings on reload after confirmed access. New tabs start with independent defaults. Criterion numbering, local links and whitespace passed. Resume at batch 109. Formatting and offline Lychee deferred to session end.

Batch 109 (AA) adds FR-029 AC-32 and AC-33. Resume the original review after same-account sign-in and confirmed access. A different account lands on its own page without fetching the previous attempt. Criterion numbering, local links and whitespace passed. Resume at batch 110. Formatting and offline Lychee deferred to session end.

Batch 110 (AA) adds FR-029 AC-34 and AC-35. Confirmed denial returns to the assignment list with an explanation. A temporary failure hides the attempt and preserves review settings for Check access again. Criterion numbering, local links and whitespace passed. Resume at batch 111. Formatting and offline Lychee deferred to session end.

Batch 111 (AA) adds FR-029 AC-36 and AC-37. Wait for explicit retries after repeated temporary failures. Disable Check access again and show progress during each check without queuing another. Criterion numbering, local links and whitespace passed. Resume at batch 112. Formatting and offline Lychee deferred to session end.

Batch 112 (AA) adds FR-029 AC-38 and AC-39. Number submitted lines and show separate starter and submission line numbers in the diff. Python verified the example with difflib. Criterion numbering, local links and whitespace passed. Resume at batch 113. Formatting and offline Lychee deferred to session end.

Batch 113 (AA) updates FR-029 AC-39 and adds AC-40 and AC-41. Use a unified diff with explicit + and − markers alongside color highlighting. Python verified the unified diff example. Criterion numbering, local links and whitespace passed. Resume at batch 114. Formatting and offline Lychee deferred to session end.

Batch 114 (AA) adds FR-029 AC-42 and AC-43. Modified files initially show three unchanged lines around changes and allow expansion. Python difflib verified separated, overlapping and adjacent ranges. Criterion numbering, local links and whitespace passed. Resume at batch 115. Formatting and offline Lychee deferred to session end.

Batch 115 (AA) adds FR-029 AC-44 and AC-45. Show each hidden line count and expand the selected section in full with one action. Python verified the counts and expansion example. Criterion numbering, local links and whitespace passed. Resume at batch 116. Formatting and offline Lychee deferred to session end.

Batch 116 (AA) adds FR-029 AC-46 and AC-47. Allow individual collapse and file-wide Expand all and Collapse all. Python verified the example ranges and preservation of both changes. Criterion numbering, local links and whitespace passed. Resume at batch 117. Formatting and offline Lychee deferred to session end.

Batch 117 (AA) adds FR-029 AC-48 and AC-49. Restore expanded sections per file and attempt across file switches, same-tab reloads and reopening from history. Criterion numbering, local links and whitespace passed. Resume at batch 118. Formatting and offline Lychee deferred to session end.

Batch 118 (AA) adds FR-029 AC-50 and AC-51. Restore per-file expansion on same-instructor sign-in with confirmed access and preserve it through temporary failures while hiding the attempt. Criterion numbering, local links and whitespace passed. Resume at batch 119. Formatting and offline Lychee deferred to session end.

Batch 119 (AA) adds FR-029 AC-52 and AC-53. Find in file searches only the selected file in either view and includes collapsed diff lines. Criterion numbering, local links and whitespace passed. Resume at batch 120. Formatting and offline Lychee deferred to session end.

Batch 120 (AA) adds FR-029 AC-54 and AC-55. Reveal only the current match’s section and restore automatically expanded sections on closing search while preserving manual expansions. Criterion numbering, local links and whitespace passed. Resume at batch 121. Formatting and offline Lychee deferred to session end.

Batch 121 (AA) adds FR-029 AC-56 and AC-57. Collapse sections opened by search when navigating away, preserve manual expansions and wrap Next and Previous with a visible match counter. Criterion numbering, local links and whitespace passed. Resume at batch 122. Formatting and offline Lychee deferred to session end.

Batch 122 (AA) adds FR-029 AC-58 and AC-59. Search literal text, ignoring case by default with an optional Match case control. Python verified both examples. Criterion numbering, local links and whitespace passed. Resume at batch 123. Formatting and offline Lychee deferred to session end.

Batch 123 (AA) adds FR-029 AC-60 and AC-61. Update results as the instructor types and show No matches with navigation disabled for a nonempty query without matches. Python verified counts of 2, 1 and 0. Criterion numbering, local links and whitespace passed. Resume at batch 124. Formatting and offline Lychee deferred to session end.

Batch 124 (AA) adds FR-029 AC-62 and AC-63. Empty queries hide the counter and No matches and disable navigation. Clearing the query immediately collapses only automatically opened sections. Criterion numbering, local links and whitespace passed. Resume at batch 125. Formatting and offline Lychee deferred to session end.

Batch 125 (AA) adds FR-029 AC-64 and AC-65. Preserve open search text and Match case across views and files within an attempt and refresh results for the selected file and view. Python verified case-sensitive counts. Criterion numbering, local links and whitespace passed. Resume at batch 126. Formatting and offline Lychee deferred to session end.

Batch 126 (AA) adds FR-029 AC-66 and AC-67. Search all diff line types and count each unchanged occurrence once. Python verified match counts and line positions against AC-39. Criterion numbering, local links and whitespace passed. Resume at batch 127. Formatting and offline Lychee deferred to session end.

Batch 127 (AA) adds FR-029 AC-68 and AC-69 for visible matches and a distinct current-match outline. Criterion numbering, links and whitespace passed. Review scope of viewer defaults before further widget questions. Monaco remains unselected and untested. Formatting and offline Lychee deferred to session end.

After batch 127 the instructor chose product-level requirements and library defaults. This supersedes earlier widget-specific acceptance criteria. FR-029 covers inspection, FR-087 covers navigation and FR-088 covers review recovery. ADR-007 proposes Monaco pending a browser trial. Updated indexes and handoff. Nix formatting passed, offline Lychee 1104 successful, 17 excluded, zero errors. Checked 88 records for consecutive criteria, 184 local handoff links, index titles and statuses, and whitespace. Earlier staged FR-029 left intact. No runtime trial yet.

Scope audit follow-up approved by instructor. FR-029 AC-11 through AC-14 require finding removed and collapsed text, citing both line numbers and seeing Python indentation-only edits. ADR-007 includes trial checks. Verified line shifts and indentation with Python. Nix formatting, criterion numbering, 185 handoff links and whitespace passed. Offline Lychee reported 1106 successes, 17 excluded and zero errors. Browser trial pending.

Batch 128 (AA) updates CON-009, FR-027 AC-07, FR-021 AC-09 and AC-10 and ADR-004. Each server validation run uses a fresh offline container. Pause dispatch until cleanup is confirmed if execution may still be active. Nix formatting, offline Lychee (1109 successful, 17 excluded, zero errors), numbering across 88 records, 188 local handoff links and whitespace passed. No runtime trial. Next clarify cleanup and operator visibility.

Gym 5f800aa covers batches 128–141. Require cleanup before queue recovery, preserve accepted work during isolation outages and apply course-wide resource and host protections to every server run. Pin one report position per expected test. ADR-005 proposes suite-qualified unittest discovery and worker-only T and M bytes for timeout and confirmed memory termination. These details and transport remain open. Nix formatting and whitespace passed. Offline Lychee had 1191 successes, 17 exclusions and no errors. Checked 89 criterion sequences and 214 handoff links. A Python fixture confirmed reversed execution preserved report order. VM isolation and resource measurements remain outstanding.

The instructor ended the drafting effort because Debugging Gym is no longer a course focus. The existing draft is sufficient. This supersedes earlier instructions to resume the interview. Verified that docs match Gym commit 5f800aa. All 89 functional and 5 quality records have numbered checks and trace references, and all five quality scenarios specify response measures. References link related specification records rather than citing individual meetings. Architecture decisions are in seven separate ADRs. The recorded formatting and offline link checks apply to the unchanged draft. No runtime trials were needed for documentation closure.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Closed the Python Gym requirements draft at 5f800aa as course priorities shifted. The draft covers 89 functional requirements and five quality scenarios, with architecture decisions kept separately. Verified criterion numbering and trace links. Formatting passed and the recorded offline link check had 1,191 successes, 17 exclusions and no errors. Remaining proposals are unresolved and runtime behavior is unverified. No further drafting is planned.
<!-- SECTION:FINAL_SUMMARY:END -->
