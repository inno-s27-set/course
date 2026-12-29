# Which tool procedures do students learn?

Keep the [exposure report](tools.md) for planning the environment.
Use exact indicator levels for preparation and learning claims.
A student can explain a supplied trace yet fail to capture one.
A successful diff review says little about restoring a checkout.
This review applies Backlog doc-22 to the [operation contracts](../operations.md).
It proposes no changes to grading, expectations or the scheduled targets.
See the [catalogue review](tool-indicators.md) for decisions on all nine candidates and three gaps.
The tables here preserve the original pilot inputs.

## Review of scheduled targets

Run `uv run python -B design/helpers/tool_pilot.py` from the course root with the [instructor checkouts](../AGENTS.md#validate-from-the-repository-root).
It compares the rows below with the validated schedule, including quiz questions, then prints a small comparison as JSON lines.
The first column gives lecture week (L), lab and exercise or practical check (C followed by lab and exercise), then the local operation key.
The second gives the key under `r.tools`.
The audit covers 60 targeted pairs across 52 operations.
Existing indicators alone cover 31 pairs, proposed indicators alone cover 18 and one Git operation needs both.
Seven pairs are incidental and three remain open.
A fit can survive a change of client, so these counts cannot predict the installation list.
No quiz currently targets a tool.
Keep any future private solution mapping in the assessment checkout and expose only aggregate completeness here.

Plain indicator keys refer to the [existing catalogue](../competencies/README.md#competency-records).
A leading + marks a proposal below.
A fit identifies the procedure or the part practised, without assigning a new level.
“Incidental” retains an interface in the inventory. “Gap” means the result leaves a distinct procedure unresolved.
An interface is an example when another client would yield equally convincing evidence of the same decision.

| Operation                        | Tool               | Fit                               | Reason                                                                                                                                 |
| -------------------------------- | ------------------ | --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| L1/shell-versus-host             | terminal-and-shell | +capture-process                  | Separating a diagnostic from output and preserving status requires shell operations.                                                   |
| L1/shell-versus-host             | nix                | +activate-shell                   | The before and after lookup makes the effect of activation visible.                                                                    |
| L1/shell-versus-host             | python-interpreter | +verify-runtime                   | The selected executable can change even when the command name stays fixed.                                                             |
| L1/verify-source                 | git                | identify-checkout, review-diff    | Matching HEAD and inspecting the staged edit answer separate questions.                                                                |
| 1.1/checkout                     | python-interpreter | +verify-runtime                   | A passing vote alone misses a wrong interpreter path or version.                                                                       |
| 1.1/recover                      | nix                | +activate-shell                   | Students retry activation in a fresh terminal and record blockers separately.                                                          |
| 1.3/capture                      | terminal-and-shell | +capture-process                  | Two labelled runs expose overwritten status or merged streams.                                                                         |
| 1.3/compare                      | git                | review-diff, +reverse-patch       | Reviewing scope precedes undoing the staged change and verifying restoration.                                                          |
| L2/opening-incident              | git                | identify-checkout                 | The timeline distinguishes the process revision from the branch tip. It shows only the identity comparison.                            |
| L2/trace-link                    | browser            | compare-trace                     | The returned IDs reveal divergence regardless of client.                                                                               |
| L2/prepare-change                | github             | trace-approval                    | Follow the approved head through a blocked merge to main.                                                                              |
| L2/prepare-change                | github-actions     | match-run                         | Event and revision distinguish the two push runs.                                                                                      |
| L2/verify-deployment             | ssh                | Incidental                        | Remote access enables replacement. The responses establish no session skill.                                                           |
| L2/verify-deployment             | browser            | match-build, replay-endpoint      | Build IDs and link results survive a client change.                                                                                    |
| 2.2/trace                        | git                | +reverse-patch                    | Comparing the parent and checking reverse applicability exercises the preflight part only.                                             |
| 2.3/review                       | github             | trace-approval                    | The reviewer, target and approved head establish the approval chain.                                                                   |
| 2.3/review                       | github-actions     | match-run                         | Match each push log to its checkout before interpreting the tally.                                                                     |
| 2.4/staging                      | browser            | match-build, replay-endpoint      | Reopen both links and compare visible versions and destinations.                                                                       |
| 3.1/start-inspect-lookup         | docker-compose     | capture-baseline                  | Service identity, uptime and the saved choice establish the starting state.                                                            |
| 3.2/record-baseline              | docker-compose     | capture-baseline                  | Both service readings anchor the later comparison.                                                                                     |
| 3.2/restart-hung-app             | docker-compose     | isolate-restart                   | Choosing only the application preserves the database.                                                                                  |
| 3.2/retry-and-verify             | curl               | Incidental                        | The supplied retry and lookup wrapper exposes the votes without requiring curl syntax.                                                 |
| 3.2/retry-and-verify             | docker-compose     | verify-recovery                   | Database identity and uptime test continuity alongside readback.                                                                       |
| 3.3/restart-postgresql           | docker-compose     | +change-container                 | A restart resets uptime while retaining identity. Row comparison alone misses that distinction.                                        |
| 3.3/replace-postgresql           | docker-compose     | +change-container                 | Only the database ID should change on replacement.                                                                                     |
| 3.3/compare-mount                | docker-compose     | +inspect-mount                    | Collecting the live destination can fail even with a correct explanation of the storage rule.                                          |
| 3.4/apply-mount-patch            | git                | Gap                               | Applying a forward patch and checking its working diff need a scope check. Staging and reversal are both unverified.                   |
| 3.4/recreate-postgresql          | docker-compose     | +change-container, +inspect-mount | Verify the recreated instance and its live data destination separately.                                                                |
| 3.4/save-locally-and-replace     | docker-compose     | +change-container, +inspect-mount | The alternating sources require repeated targeted replacements and live mount readings.                                                |
| 3.4/deploy-patch                 | lab-script         | Incidental                        | The supplied launcher serves a revision check. A whole deployment prerequisite leaves the procedure open.                              |
| 3.4/save-and-replace-in-staging  | docker-compose     | +change-container, +inspect-mount | Repeat the source changes on staging and verify the active backing store independently.                                                |
| C3.2/retry                       | curl               | Incidental                        | The sampled retry judges readback through a wrapper. The broad recovery target specifies no client.                                    |
| C3.2/compare-services            | docker-compose     | verify-recovery                   | The check asks for continuity evidence. Compose is one way to obtain it.                                                               |
| C3.4/inspect-mount               | docker-compose     | +inspect-mount                    | Comparing live sources needs a reading. Confirm who obtains it before claiming assessed collection.                                    |
| 4.1/connect-and-compare-checkout | ssh                | +connect-host, identify-checkout  | A correct commit on the wrong VM would pass a revision-only comparison.                                                                |
| 4.2/check-viewer-binding         | ssh                | +forward-viewer                   | A private listener and reachable tunnel must both be established.                                                                      |
| 4.2/check-viewer-binding         | openobserve        | Incidental                        | Opening a prefiltered view tests reachability. No filter construction is visible.                                                      |
| 4.2/match-control-event          | openobserve        | match-events                      | Time, path and status match the control in the prepared view.                                                                          |
| 4.2/inspect-publication-route    | docker-compose     | map-endpoints                     | Reading the live publication helps identify the loopback endpoint. Route interpretation needs separate proxy evidence.                 |
| 4.3/advance-checkout             | git                | Gap                               | Advancing to a patch can fail even when a student can identify the final checkout. No update procedure is specified as a prerequisite. |
| 4.3/redeploy-and-compare         | docker-compose     | match-build                       | The serving revision supports comparison. The broad prerequisite leaves the redeploy procedure unspecified.                            |
| 4.3/match-events                 | openobserve        | match-events                      | Three fresh matches support correlation. Independent search remains unverified.                                                        |
| 4.3/recheck-publication          | ssh                | +forward-viewer                   | Recheck the private binding and tunnel after deployment.                                                                               |
| 4.3/recheck-publication          | openobserve        | Incidental                        | Refreshing the view confirms access only.                                                                                              |
| L7/match-voter-account           | pgadmin            | select-record                     | Browsing illustrates the two columns that identify one choice. Only the concept is scheduled.                                          |
| L7/filter-choices                | pgadmin            | select-record                     | A two-column filter isolates the case in any query client.                                                                             |
| L7/join-accounts                 | pgadmin            | Gap                               | A correct join requires matching the account key. The whole competency leaves join cardinality untested.                               |
| L7/rerun-after-switch            | pgadmin            | compare-rows                      | A separate session reveals the committed change and unchanged controls.                                                                |
| L7/group-before-after            | pgadmin            | match-population                  | The poll filter changes the counted population independently of client.                                                                |
| 7.2/adapt-lookup                 | psql               | compare-rows                      | Choosing both filters supplies the before row for the Intermediate comparison.                                                         |
| 7.2/save-choices                 | psql               | Incidental                        | Saving both polls supplies a baseline. No export method or comparison is elicited here.                                                |
| 7.2/capture-switch               | browser-devtools   | +capture-request                  | Preserving the exchange and extracting its ID requires acquisition before correlation.                                                 |
| 7.2/repeat-lookup                | psql               | compare-rows                      | Reusing the filters completes the same comparison. Count one before and after case.                                                    |
| 7.2/locate-handler               | vs-code            | find-handler                      | The route to handler match can be shown in any editor. The prerequisite is broader.                                                    |
| 7.2/join-accounts                | psql               | compare-rows                      | The join labels unchanged controls. Correct comparison alone cannot certify join construction.                                         |
| 7.3/group-filtered-choices       | psql               | match-population                  | The extra row explains the unfiltered total across clients.                                                                            |
| C7.2/compare-choices             | psql               | compare-rows                      | Saved rows suffice to judge the changed and unchanged cases.                                                                           |
| C7.3/compare-inputs              | psql               | match-population                  | Judging the extra input requires population evidence, which can be supplied.                                                           |
| C7.3/compare-tallies             | python-interpreter | explain-mechanism                 | A supplied replay isolates the faulty tally on identical inputs. Runtime selection goes untested.                                      |
| C7.4/compare-candidates          | python-interpreter | find-escape                       | Equal totals with different splits reveal the missed violation even with a prepared runner.                                            |

## Candidate indicators

Each row names a parent CMP key, local indicator and registered tool reference.
At Basic, follow the given steps and explain the observed result.
At Intermediate, choose and justify a method independently for a changed case.
At Advanced, handle ambiguity and explain what remains uncertain.
The three performances include the evidence to inspect.
These are proposals for separate practice where errors require different feedback.
Each contributes to an existing engineering outcome.
There is no case here for a new [competency](../competencies/README.md#when-to-add-a-competency) with its own recurring decision and budget.
Review equivalent interfaces before wider adoption.
The named binding applies to the particular procedure shown here.

| Parent                        | Indicator        | Reference                  | Basic                                                                                                                                 | Intermediate                                                                                                                      | Advanced                                                                                                                                        |
| ----------------------------- | ---------------- | -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| run-known-revision            | activate-shell   | r.tools.nix                | Follow the locked activation in a fresh terminal and show how the executable path changed. Record a blocker as an incomplete attempt. | Choose the correct project shell for a second checkout and justify it with directory, lock and executable paths.                  | Isolate a stale nested shell and demonstrate a clean retry with before and after paths and a limit on reproducibility.                          |
| run-known-revision            | verify-runtime   | r.tools.python-interpreter | Resolve Python and run the supplied case, recording path, version and output.                                                         | Choose between two interpreters for a changed project and justify the selection from version constraints and a test run.          | Diagnose differing launcher and script runtimes using both executable identities and a controlled rerun that explains the discrepancy.          |
| run-known-revision            | capture-process  | r.tools.terminal-and-shell | Redirect both streams separately and save the immediate status, returning labelled files and the code.                                | Adapt capture for another command and explain which invocation failed from paired streams and statuses.                           | Detect a pipeline masking a failure and show stage statuses and an isolated rerun that bounds the fault.                                        |
| prepare-change                | reverse-patch    | r.tools.git                | Check and reverse the supplied staged patch, showing index and working tree diffs before and after.                                   | Undo one change among unrelated edits and justify the preserved hunks with both diffs.                                            | Detect overlapping edits, demonstrate a safe partial reversal or stop, and document the conflict and preserved work.                            |
| recover-service               | change-container | r.tools.docker-compose     | Follow a single-service restart or recreation and show IDs and uptimes for both services.                                             | Choose between restart and recreation after a configuration change and justify it with live configuration and service identities. | When dependencies also change, reconstruct the affected set from events and IDs and explain which continuity claims fail.                       |
| recover-service               | inspect-mount    | r.tools.docker-compose     | Inspect the running service and pair its mount source and destination with the write path.                                            | Choose the relevant mount among several and justify the backing store from resolved paths and a readback.                         | Reconcile conflicting declarations and live mounts across replacement with instance IDs, source history and an explicit limit on data recovery. |
| run-known-revision            | connect-host     | r.tools.ssh                | Connect to the assigned VM and distinguish local and remote contexts with the destination, remote identity and checkout ID.           | Choose among aliases for a changed assignment and justify the host with resolved destination and remote checkout evidence.        | Investigate a conflicting identity, recording expected and observed identifiers and a justified stop or independently verified reconnection.    |
| localize-reachability-failure | forward-viewer   | r.tools.ssh                | Follow a local forward and show the VM loopback listener, tunnel endpoints and viewer response.                                       | Adapt the forward to a busy client port and justify the changed endpoint with listener and response evidence.                     | Separate tunnel failure from upstream failure with direct and forwarded controls and show whether the private binding survived.                 |
| trace-behavior                | capture-request  | r.tools.browser-devtools   | Preserve one Network exchange and identify its path, choice, status and response ID.                                                  | Isolate a changed action in mixed traffic and justify the selected method, path and payload against a distractor.                 | Order retries or redirects by identifiers and timing and explain why the capture alone cannot establish a committed write.                      |

## Worked example — comparing the two reports

The [pilot](../helpers/tool_pilot.py) joins exact learning references to the candidate table.
It runs each selected operation twice, first as scheduled and then with explicitly hypothetical Basic references.
Those additions test the proposed representation.
Review the evidence before adopting any of them.
For existing, portable indicators the pilot also accepts a local binding to a particular level when the student or presenter actually uses a client.
An empty binding records supplied or previously saved evidence.
A choice group records acceptable alternatives without selecting a client.
Each line includes the operation ID, timing, guidance, current inventory and learning references.
The `report` list uses the [existing renderer](../helpers/render/render_tools.py) to show categories and check eligibility alongside `scheduled` and `trial`.
Neither the inventory nor the report supplies learning references.

| Case                                          | Current [report](tools.md)         | What the pilot can support                                                                                                                                                                                                                  |
| --------------------------------------------- | ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lecture 1 shell comparison and Lab 1 recovery | Nix demonstrated and practised     | The scheduled smoke and interpretation levels alone name no Nix procedure. Adding activation gives separate staff introduction and guided practice. Docker remains an availability probe.                                                   |
| Lab 4 checkout                                | SSH practised                      | Empty practice gives no current learning claim. The trial adds guided host selection. Confirm remote identity separately from matching a commit.                                                                                            |
| Lab 4 control match                           | OpenObserve practised              | The prepared view is a local example. Matching a supplied event in the trial retains Basic correlation and removes any claim of log collection. Require a student-selected stream, filter and fresh event before proposing search practice. |
| Lab 7 switch and handler                      | DevTools and VS Code assumed       | The trial explicitly requires Basic capture. Verify that level and earlier preparation before adoption. Whole code location gives no editor demand.                                                                                         |
| Lab 7 lookup and snapshot                     | Both count toward psql practice    | Only the lookup has an Intermediate comparison target. Bind psql locally as the query client. Allowing pgAdmin instead yields one choice, never two prerequisites. Saving a snapshot adds nothing.                                          |
| Lab 7 filter demonstration check              | Individual practical includes psql | Basic comparison of saved rows retains judgment without client credit. A live-query variant can name a client for this check only. Sampling and help still limit interpretation.                                                            |

Across these nine operations the current report targets eleven operation–tool pairs.
Under the scheduled references, two local examples identify clients and the check uses saved evidence.
No scheduled level in this sample fixes an interface by itself.
The trial adds four procedure bindings across three tools (Nix, SSH and DevTools).
It also changes which examples need a client.
The other two tools in the opening lecture demonstration remain outside this small trial.

Read an empty derived list as no supported tool claim in this pilot.
It does not certify a complete environment review.
A missing selection remains unknown.
Explicit empty lists record a reviewed absence.
An omitted target list on a check stays incomplete.
Weekly lecture lists and supplementary evidence can describe exposure outside operations.
Retain these separately when comparing totals.
Never infer introduction from mention, preparation from use, practice from modelling or attainment from a planned check.

## Migration recommendation

1. Use the [catalogue decisions](tool-indicators.md) to review each proposed binding with catalogue owners.
   Check real examples, changed cases and available time.
   Keep an unlevelled procedure in a review queue with its operation, evidence and proposed relationship until a level is justified.
   Keep bare indicators out of the current contracts.
2. Extend the catalogue and registry to validate tool references and the operation contracts to distinguish an intrinsic interface, a selected example, an acceptable choice group and supplied evidence.
   Require an exact relationship and level for each learning binding.
   Preserve the same tool at multiple levels and relationships.
   Retire `tools.targeted` as a second learning classification only after every target has a reviewed replacement or an explicit gap.
3. Keep an independent run inventory covering incidental clients, wrappers, setup, staff and student environments and unresolved choices.
   Move `tools.supporting` there before retiring the field.
   Preserve missing versus empty declarations and merge only definite selections for installation lists.
4. Move reusable procedure descriptions from `tools.details` to indicators.
   Keep local scope and scope ID, performance, support, source and locator on the operation binding or inventory entry.
   Inherit actor, guidance, changed case, week, order, parent duration and checkpoint from the schedule.
   Count parent minutes once.
   Keep check eligibility, sampling and private solution evidence with their owners.
5. Compare both renderers by operation, scope and relationship before switching coverage and readiness reports.
   Preserve supplemental week-end evidence and unresolved inputs.
   Route cross-week preparation to TASK-192 and expectations and assessment evidence to TASK-221.
   Leave the live [contracts](../operations.md) and grading unchanged during this review.
