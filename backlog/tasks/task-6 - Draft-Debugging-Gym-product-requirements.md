---
id: TASK-6
title: Draft Debugging Gym product requirements
status: In Progress
assignee:
  - '@codex'
created_date: '2026-12-17T17:58:37Z'
updated_date: '2026-12-19T15:42:41Z'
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
- [ ] #1 Functional and quality records include testable criteria and source references.
- [ ] #2 The draft separates product scope from architecture decisions.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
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
<!-- SECTION:NOTES:END -->
