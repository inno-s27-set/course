# Which tool procedures warrant separate practice?

The [catalogue](../competencies/README.md) includes seven new indicators.
Four further procedures need evidence of repeat practice.
The [operation review](#operation-review) records how each former target maps to the [live report](tools.md).
Entry, minimum and target judgments for the seven remain pending.
Grading is unchanged.

## Adopted indicators

This review preserves the earlier operation mappings and practice proposals.
The [competency records](../competencies/README.md) now declare tools for each performance.
The [live report](tools.md) also reads legacy operation bindings during migration.

### run-known-revision/activate-shell

Activate the locked project shell in the intended session.
The student runs `nix develop` and verifies command lookup in the shell.
A passing smoke test can come from a host installation after activation failed.
See [level evidence](../competencies/cmp/run-known-revision.md) for the three performances.

### run-known-revision/verify-runtime

Verify which interpreter executes the case.
All levels verify Python. Basic also requires resolving the command in the shell.
Even in the correct shell, a launcher can select a different runtime.
See [level evidence](../competencies/cmp/run-known-revision.md) for the three performances.

### run-known-revision/capture-process

Capture a command’s output, diagnostics and exit status separately.
Use shell redirection and capture the exit status immediately.
A student who interprets supplied results correctly can save the status of the display command instead.
See [level evidence](../competencies/cmp/run-known-revision.md) for the three performances.

### prepare-change/apply-and-reverse-patch

Apply or reverse a patch within the intended scope while preserving other work.
Merge `reverse-patch` and the forward application gap.
Use Git to check and change the index and working tree.
Reviewing a diff or staging a hunk cannot establish that the requested transition occurred.

For each direction, record the starting staged and unstaged diffs, intended paths and hunks, target layers and direction-specific applicability check.
After execution compare both diffs against that baseline.
Application adds the intended change and reversal removes it.
Unrelated edits must survive in their original layers.
A working-tree-only application must leave the index unchanged.
A successful preflight establishes neither transition.
Keep directions separate in evidence even when both use the same key.
See [level evidence](../competencies/cmp/prepare-change.md) for the three performances.

### recover-service/change-container

Restart or recreate the selected container and verify its lifecycle.
Use Docker Compose to target the service and compare IDs and start times.
Comparing supplied IDs alone leaves the command unobserved.
A correctly scoped restart can leave stale configuration in place.
Keep `isolate-restart` for deciding which service to disturb.
See [level evidence](../competencies/cmp/recover-service.md) for the three performances.

### recover-service/inspect-mount

Identify the live storage backing a service’s write path.
Resolve the service in Docker Compose and read the live mount with Docker.
When a wrapper performs these steps, check which readings the student actually obtains and understands.
Correct readback can conceal an unintended volume, and the declared configuration can differ from the running mount.
See [level evidence](../competencies/cmp/recover-service.md) for the three performances.

### inspect-stored-state/join-records

Join records on the intended keys and verify the number of matches per source record.
Judge the predicate and per-key matches from the supplied rows.
This reasoning alone establishes no proficiency in pgAdmin or psql.
A correct filter and plausible comparison can survive a dropped row and a duplicate that cancel in the total.
See [level evidence](../competencies/cmp/inspect-stored-state.md) for the three performances.

## Worked example — practice within existing activities

These are proposed substitutions within the [course budget](../constraints/con/course-workload.md).
Times are parent activity limits, counted once across indicators.
The variants are untested.
If a variant overruns, drop it and record a repeat-practice gap before claiming coverage.
Protect setup recovery, independent attempts and scheduled checks.

- **Activation and runtime** — In [Lab 1 checkout and recovery](../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) (65 and 45 minutes), guide activation and compare lookup with the executing Python on the first vote.
  For the fresh-terminal retry, start outside the project with a host Python available.
  Have students choose the directory and distinguish host and project runtimes using the same vote.
  Use the retry itself for both decisions.
- **Process capture** — In [Lab 1 capture](../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) (15 minutes), guide the working switch, then leave adaptation to the missing script to the student.
  Reuse the two runs and replace copying the second invocation with choosing it.
- **Patch** — Guide the staged round trip in [Lab 1 compare](../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) (30 minutes).
  In [Lab 3 repair](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) (50 minutes), use the existing mount fix as the changed case.
  Have students choose working-tree-only application and compare both layers around the edit.
  This repeats forward application.
  A changed reversal with unrelated work still needs a separate trial.
- **Container and mount** — In [Lab 3 replacement](../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) (35 minutes), guide the restart and replacement and compare the live mount at `/backup` with writes to `/data`.
  In the same 50-minute repair above, leave the restart versus recreation decision open for the changed destination.
  Reuse the records–spare–records sequence to identify the active source at a fixed destination.
  Collect ID, start time, mount and lookup in one row per intervention.
- **Join** — In [Lecture 7 lookup](../../lectures/lecture-07/session.ncl#L114) (20 minutes), model matching voter IDs to account IDs, then have students predict and check matches for a second voter in the same result.
  In [Lab 7 join](../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) (15 minutes), use the saved two-poll rows after the initial ten-minute attempt.
  Ask for the predicate before showing the hint.
  Check one account per original poll–voter pair, including Ana in both polls, alongside the existing control comparison.

## Operation handoff

The [Lab 1 instructions](../../labs/lab-01/lab/exercises/exercise-01/README.md) require before and after paths, version, output and a fresh retry.
The [capture exercise](../../labs/lab-01/lab/exercises/exercise-03/README.md) separates streams and status.
The [Lab 3 comparison record](../../labs/lab-03/README.md#record-a-comparison) requires IDs, start times, data directory and live mount readings before and after every intervention on both hosts.
These requirements support the Basic practice entries below.
The changed cases above remain proposals.
A guided attempt supplies no independent attainment judgment.

### Adopted procedures by operation

- [L1/shell-versus-host](../../lectures/lecture-01/session.ncl#L94) — `introduces` activation, runtime lookup and capture.
  Paths, diagnostic and immediate status model parts of each procedure.
  Verify the running version and separate stream records before mapping full performances.
- [1.1/checkout and 1.1/recover](../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) — `practises` runtime verification through executable paths, version and first vote at checkout, then activation through a fresh retry.
  Record a blocker or partner-only step as incomplete.
  Docker availability adds no procedure.
- [1.3/capture and 1.3/compare](../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) — `practises` paired stream and status capture, then patch handling.
  Keep Basic diff review.
  The staged diff, clean status and restored vote support the round trip but omit paired layer comparisons.
- [2.2/trace](../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) — `practises` reverse preflight only through parent comparison and the check result. [2.3/review](../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) executes the supplied reversal as support.
  Neither establishes independent preservation of edits.
- [3.3/restart-postgresql, replace-postgresql and compare-mount](../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) — `practises` lifecycle through identity and uptime changes in the first two operations and mount inspection through the destination mismatch in the third.
  The steps supply the intervention.
- [3.4/apply-mount-patch](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) — `requires` forward application.
  The destination diff omits preservation evidence.
  Keep this assumption separate from the proposed practice variant.
- [3.4/recreate-postgresql, save-locally-and-replace and save-and-replace-in-staging](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) — `practises` both lifecycle and mount inspection.
  Retain instance and mount readings for recreation and separate source sequences and readbacks for local and staging replacements.
  A lookup alone proves neither procedure.
- [C3.4/inspect-mount](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) — Potential `assesses` for collection only if the student obtains the live readings.
  Comparing supplied sources supports interpretation alone.
- [L7/join-accounts](../../lectures/lecture-07/session.ncl#L114) — Intended `introduces` for the voter-to-account predicate.
  Matching names and a whole competency reference leave multiplicity open.
- [7.2/join-accounts](../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) — Intended `practises` for joining.
  Keep Basic `compare-rows` for unchanged controls.
  The supplied query and saved rows leave key selection and per-key counts unverified.
  C7.2 comparison of saved rows adds no join assessment.

### Deferred procedures by operation

- **Defer `run-known-revision/connect-host`** — [4.1/connect-and-compare-checkout](../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) suggests `practises` through the assigned VM, requested revision and checkout ID.
  Keep checkout identification separate.
  A matching commit can mask the wrong host.
  Require a second destination choice with independently verified remote identity before adoption.
  Subsequent commands in the same session supply no repeat.
- **Defer `localize-reachability-failure/forward-viewer`** — [4.2/check-viewer-binding](../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) suggests `practises` through the private listener and tunnel response. [4.3/recheck-publication](../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) repeats the binding check and refresh only.
  Endpoint mapping can succeed with a prebuilt tunnel.
  Reserve a changed local port and inspect both tunnel endpoints on a fresh forward before adoption.
- **Defer `run-known-revision/update-checkout`** — [4.3/advance-checkout](../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) suggests `requires` through the binding diff and unchanged viewer configuration.
  Identifying the target commit can miss lost edits.
  Neither a guided safe update nor a changed checkout with local work is budgeted.
  Require starting and ending revisions, local diffs and evidence of preservation or a justified stop.
  Patch application alone need not move the checkout.
- **Defer `trace-behavior/capture-request`** — [7.2/capture-switch](../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) suggests `requires` through a preserved exchange with path, choice, status and response ID.
  Matching a saved ID misses capture failures.
  The first ten minutes protect an independent attempt.
  Locate earlier guided capture and a changed action amid competing requests before adoption.
  A later page refresh alone supplies neither.

Review unresolved levels against the scheduled evidence before assigning credit.
A deferred prerequisite remains a preparation gap for TASK-192.
No trial supplies an entry requirement, passing minimum or individual attainment judgment.

## Operation review

This comparison covers all 60 former targets in 52 operations at course revision `d131741`.
Read L as lecture week, C as a sampled check, and each number pair as lab and exercise.
The former relationship translates the old role into the corresponding intended learning relationship.
The replacement names the exact level and its connection to the interface.
The [generated report](tools.md) follows the live schedule.
This table records the migration decision only.

Of the 60 pairs, 33 keep an interface at one or more exact levels, five assess interpretation of supplied or saved evidence, seven are incidental and 15 lack a justified level.
The two lookup operations in Lab 7 contribute to one comparison.
Saved rows need no query client at the check.
The mount comparison and supplied runners still need Compose or Python to produce evidence, even though their assessments judge interpretation.
The Lab 4 build and route checks permit equivalent methods.
Their former incomplete classifications now record environment needs without assuming a tested interface.
No private quiz solution contributed a former tool target.
All prior incidental selections and local evidence annotations carry over.
The optional Docker probe requires no installation.
Activity order, budgets, guidance, supplementary evidence and sampling remain with their original owners.

| Operation                        | Former tool        | Former relationship | Replacement                                                                           | Evidence and limits                                                                                                                    |
| -------------------------------- | ------------------ | ------------------- | ------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| L1/shell-versus-host             | terminal-and-shell | introduces          | Inventory only, level unresolved                                                      | Separating a diagnostic from output and preserving status requires shell operations.                                                   |
| L1/shell-versus-host             | nix                | introduces          | Inventory only, level unresolved                                                      | The before and after lookup makes the effect of activation visible.                                                                    |
| L1/shell-versus-host             | python-interpreter | introduces          | Inventory only, level unresolved                                                      | The selected executable can change even when the command name stays fixed.                                                             |
| L1/verify-source                 | git                | introduces          | introduces identify-checkout/basic (example) · introduces review-diff/basic (example) | Matching HEAD and inspecting the staged edit answer separate questions.                                                                |
| 1.1/checkout                     | python-interpreter | practises           | practises verify-runtime/basic (example)                                              | A passing vote alone misses a wrong interpreter path or version.                                                                       |
| 1.1/recover                      | nix                | practises           | practises activate-shell/basic (intrinsic)                                            | Students retry activation in a fresh terminal and record blockers separately.                                                          |
| 1.3/capture                      | terminal-and-shell | practises           | practises capture-process/basic (intrinsic)                                           | Two labelled runs expose overwritten status or merged streams.                                                                         |
| 1.3/compare                      | git                | practises           | practises review-diff/basic (example)                                                 | Reviewing scope precedes undoing the staged change and verifying restoration.                                                          |
| L2/opening-incident              | git                | introduces          | introduces identify-checkout/basic (example)                                          | The timeline distinguishes the process revision from the branch tip. It shows only the identity comparison.                            |
| L2/trace-link                    | browser            | introduces          | introduces compare-trace/basic (example)                                              | The returned IDs reveal divergence regardless of client.                                                                               |
| L2/prepare-change                | github             | introduces          | introduces trace-approval/basic (example)                                             | Follow the approved head through a blocked merge to main.                                                                              |
| L2/prepare-change                | github-actions     | introduces          | introduces match-run/basic (example)                                                  | Event and revision distinguish the two push runs.                                                                                      |
| L2/verify-deployment             | ssh                | introduces          | Inventory only                                                                        | Remote access enables replacement. The responses establish no session skill.                                                           |
| L2/verify-deployment             | browser            | introduces          | introduces match-build/basic (example) · introduces replay-endpoint/basic (example)   | Build IDs and link results survive a client change.                                                                                    |
| 2.2/trace                        | git                | practises           | Inventory only, level unresolved                                                      | Comparing the parent and checking reverse applicability exercises the preflight part only.                                             |
| 2.3/review                       | github             | practises           | practises trace-approval/basic (example)                                              | The reviewer, target and approved head establish the approval chain.                                                                   |
| 2.3/review                       | github-actions     | practises           | practises match-run/basic (example)                                                   | Match each push log to its checkout before interpreting the tally.                                                                     |
| 2.4/staging                      | browser            | practises           | practises match-build/basic (example) · practises replay-endpoint/basic (example)     | Reopen both links and compare visible versions and destinations.                                                                       |
| 3.1/start-inspect-lookup         | docker-compose     | practises           | practises capture-baseline/basic (example)                                            | Service identity, uptime and the saved choice establish the starting state.                                                            |
| 3.2/record-baseline              | docker-compose     | practises           | practises capture-baseline/basic (example)                                            | Both service readings anchor the later comparison.                                                                                     |
| 3.2/restart-hung-app             | docker-compose     | practises           | practises isolate-restart/basic (example)                                             | Choosing only the application preserves the database.                                                                                  |
| 3.2/retry-and-verify             | curl               | practises           | Inventory only                                                                        | The supplied retry and lookup wrapper exposes the votes without requiring curl syntax.                                                 |
| 3.2/retry-and-verify             | docker-compose     | practises           | practises verify-recovery/basic (example)                                             | Database identity and uptime test continuity alongside readback.                                                                       |
| 3.3/restart-postgresql           | docker-compose     | practises           | practises change-container/basic (example)                                            | A restart resets uptime while retaining identity. Row comparison alone misses that distinction.                                        |
| 3.3/replace-postgresql           | docker-compose     | practises           | practises change-container/basic (example)                                            | Only the database ID should change on replacement.                                                                                     |
| 3.3/compare-mount                | docker-compose     | practises           | practises inspect-mount/basic (example)                                               | Collecting the live destination can fail even with a correct explanation of the storage rule.                                          |
| 3.4/apply-mount-patch            | git                | requires            | Inventory only, level unresolved                                                      | Applying a forward patch and checking its working diff need a scope check. Staging and reversal are both unverified.                   |
| 3.4/recreate-postgresql          | docker-compose     | practises           | practises change-container/basic (example) · practises inspect-mount/basic (example)  | Verify the recreated instance and its live data destination separately.                                                                |
| 3.4/save-locally-and-replace     | docker-compose     | practises           | practises change-container/basic (example) · practises inspect-mount/basic (example)  | The alternating sources require repeated targeted replacements and live mount readings.                                                |
| 3.4/deploy-patch                 | lab-script         | requires            | Inventory only                                                                        | The supplied launcher serves a revision check. A whole deployment prerequisite leaves the procedure open.                              |
| 3.4/save-and-replace-in-staging  | docker-compose     | practises           | practises change-container/basic (example) · practises inspect-mount/basic (example)  | Repeat the source changes on staging and verify the active backing store independently.                                                |
| C3.2/retry                       | curl               | assesses            | Inventory only                                                                        | The sampled retry judges readback through a wrapper. The broad recovery target specifies no client.                                    |
| C3.2/compare-services            | docker-compose     | assesses            | assesses verify-recovery/basic (example)                                              | The check asks for continuity evidence. Compose is one way to obtain it.                                                               |
| C3.4/inspect-mount               | docker-compose     | assesses            | assesses explain-mechanism/basic (supplied or saved)                                  | Comparing live sources needs a reading. Confirm who obtains it before claiming assessed collection.                                    |
| 4.1/connect-and-compare-checkout | ssh                | practises           | Inventory only, level unresolved                                                      | A correct commit on the wrong VM would pass a revision-only comparison.                                                                |
| 4.2/check-viewer-binding         | ssh                | practises           | Inventory only, level unresolved                                                      | A private listener and reachable tunnel must both be established.                                                                      |
| 4.2/check-viewer-binding         | openobserve        | practises           | Inventory only                                                                        | Opening a prefiltered view tests reachability. No filter construction is visible.                                                      |
| 4.2/match-control-event          | openobserve        | practises           | practises match-events/basic (example)                                                | Time, path and status match the control in the prepared view.                                                                          |
| 4.2/inspect-publication-route    | docker-compose     | requires            | Inventory only, level unresolved                                                      | Reading the live publication helps identify the loopback endpoint. Route interpretation needs separate proxy evidence.                 |
| 4.3/advance-checkout             | git                | requires            | Inventory only, level unresolved                                                      | Advancing to a patch can fail even when a student can identify the final checkout. No update procedure is specified as a prerequisite. |
| 4.3/redeploy-and-compare         | docker-compose     | requires            | Inventory only, level unresolved                                                      | The serving revision supports comparison. The broad prerequisite leaves the redeploy procedure unspecified.                            |
| 4.3/match-events                 | openobserve        | practises           | practises match-events/basic (example)                                                | Three fresh matches support correlation. Independent search remains unverified.                                                        |
| 4.3/recheck-publication          | ssh                | practises           | Inventory only, level unresolved                                                      | Recheck the private binding and tunnel after deployment.                                                                               |
| 4.3/recheck-publication          | openobserve        | practises           | Inventory only                                                                        | Refreshing the view confirms access only.                                                                                              |
| L7/match-voter-account           | pgadmin            | introduces          | Inventory only, level unresolved                                                      | Browsing illustrates the two columns that identify one choice. Only the concept is scheduled.                                          |
| L7/filter-choices                | pgadmin            | introduces          | introduces select-record/basic (example)                                              | A two-column filter isolates the case in any query client.                                                                             |
| L7/join-accounts                 | pgadmin            | introduces          | Inventory only, level unresolved                                                      | A correct join requires matching the account key. The whole competency leaves join cardinality untested.                               |
| L7/rerun-after-switch            | pgadmin            | introduces          | introduces compare-rows/basic (example)                                               | A separate session reveals the committed change and unchanged controls.                                                                |
| L7/group-before-after            | pgadmin            | introduces          | introduces match-population/basic (example)                                           | The poll filter changes the counted population independently of client.                                                                |
| 7.2/adapt-lookup                 | psql               | practises           | practises compare-rows/intermediate (example)                                         | Choosing both filters supplies the before row for the Intermediate comparison.                                                         |
| 7.2/save-choices                 | psql               | practises           | Inventory only                                                                        | Saving both polls supplies a baseline. No export method or comparison is elicited here.                                                |
| 7.2/capture-switch               | browser-devtools   | requires            | Inventory only, level unresolved                                                      | Preserving the exchange and extracting its ID requires acquisition before correlation.                                                 |
| 7.2/repeat-lookup                | psql               | practises           | practises compare-rows/intermediate (example)                                         | Reusing the filters completes the same comparison. Count one before and after case.                                                    |
| 7.2/locate-handler               | vs-code            | requires            | Inventory only, level unresolved                                                      | The route to handler match can be shown in any editor. The prerequisite is broader.                                                    |
| 7.2/join-accounts                | psql               | practises           | practises compare-rows/basic (example)                                                | The join labels unchanged controls. Correct comparison alone cannot certify join construction.                                         |
| 7.3/group-filtered-choices       | psql               | practises           | practises match-population/basic (example)                                            | The extra row explains the unfiltered total across clients.                                                                            |
| C7.2/compare-choices             | psql               | assesses            | assesses compare-rows/basic (supplied or saved)                                       | Saved rows suffice to judge the changed and unchanged cases.                                                                           |
| C7.3/compare-inputs              | psql               | assesses            | assesses match-population/basic (supplied or saved)                                   | Judging the extra input requires population evidence, which can be supplied.                                                           |
| C7.3/compare-tallies             | python-interpreter | assesses            | assesses explain-mechanism/basic (supplied or saved)                                  | A supplied replay isolates the faulty tally on identical inputs. Runtime selection goes untested.                                      |
| C7.4/compare-candidates          | python-interpreter | assesses            | assesses find-escape/basic (supplied or saved)                                        | Equal totals with different splits reveal the missed violation even with a prepared runner.                                            |
