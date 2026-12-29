# Which tool procedures warrant separate practice?

Adopt seven indicators under existing competencies and defer four.
The seven include one merger of two [pilot entries](tool-procedures.md#review-of-scheduled-targets).
These are recommendations for TASK-292.
The [catalogue](../competencies/README.md), operation contracts, schedule, expectations and grading remain unchanged.

Each heading gives the parent and local key.
The first sentence gives the action.
At Basic the student follows supplied steps and explains the result.
At Intermediate the student independently chooses and justifies a method for a changed case.
At Advanced the student adapts it to ambiguity and states what remains uncertain.
Each level below pairs the performance with evidence an instructor can inspect.
Tool keys are relative to `r.tools`.
An intrinsic interface is part of the action.
Interchangeable clients must expose the same evidence.
An example names only the local implementation.

## Adopted indicators

### run-known-revision/activate-shell

Activate the locked project shell in the intended session.
Nix (`nix`) is intrinsic to this locked-shell procedure.
A passing smoke test can come from a host installation after activation failed.

- **Basic** — Enter the designated shell in a fresh terminal and explain the change in command lookup. Show the project directory, activation result and both paths.
- **Intermediate** — Choose the shell for another checkout. Show how the chosen directory, lock file and resolved executable agree.
- **Advanced** — Investigate a nested shell that already exposes the expected path. Compare a clean retry with the nested session and explain what matching paths leave unknown about dependencies.

### run-known-revision/verify-runtime

Verify which interpreter executes the case.
`python-interpreter` is the course example.
Even in the correct shell, a launcher can select a different runtime.

- **Basic** — Resolve the supplied command and explain which Python ran the first case. Show the lookup, running executable, version and output.
- **Intermediate** — Select between two runtimes for a changed project. Match the observed version to the project constraint and show the selected executable and test result.
- **Advanced** — Investigate disagreement between a launcher and direct invocation. Show both runtime identities and a controlled rerun, separating the effect of runtime selection from unresolved environment differences.

### run-known-revision/capture-process

Capture a command’s output, diagnostics and exit status separately.
`terminal-and-shell` is intrinsic to shell redirection and immediate status capture.
A student who interprets supplied results correctly can save the status of the display command instead.

- **Basic** — Redirect both streams and save the status immediately. Label the invocation, two files and code and explain an empty stream.
- **Intermediate** — Adapt the capture to a different command. Compare two labelled sets of streams and codes and identify which invocation failed and why.
- **Advanced** — Investigate a pipeline that hides a failure. Show stage statuses and an isolated rerun and bound which stage the evidence implicates.

### prepare-change/apply-and-reverse-patch

Apply or reverse a patch within the intended scope while preserving other work.
Merge `reverse-patch` and the forward application gap.
Git (`git`) is intrinsic to the index and working tree distinction.
Reviewing a diff or staging a hunk cannot establish that the requested transition occurred.

For each direction, record the starting staged and unstaged diffs, intended paths and hunks, target layers and direction-specific applicability check.
After execution compare both diffs against that baseline.
Application adds the intended change and reversal removes it.
Unrelated edits must survive in their original layers.
A working-tree-only application must leave the index unchanged.
A successful preflight establishes neither transition.
Keep directions separate in evidence even when both use the same key.

- **Basic** — Follow a supplied round trip and explain the changes. Show both checks and the two diffs at start, after application and after reversal, including empty results.
- **Intermediate** — Choose direction and layers for a changed request among unrelated edits. Annotate the before and after diffs to justify the exact hunks changed and preserved.
- **Advanced** — Handle overlapping edits. Show the conflicting context, a safe stop or verified partial result, both final diffs and which requested changes remain outstanding.

### recover-service/change-container

Restart or recreate the selected container and verify its lifecycle.
`docker-compose` is interchangeable with a client that can target the same service and expose instance evidence.
A correctly scoped restart can leave stale configuration in place.
Keep `isolate-restart` for deciding which service to disturb.

- **Basic** — Follow the specified operation and explain whether it replaced the instance. Show both services’ IDs and start times before and after.
- **Intermediate** — Choose an operation for a changed configuration. Justify it with the effective setting, identity transition and unaffected service’s start time.
- **Advanced** — Investigate unexpected dependency restarts. Reconstruct affected instances from timestamps, events and IDs and identify gaps in continuity evidence.

### recover-service/inspect-mount

Identify the live storage backing a service’s write path.
`docker-compose` is a local example. Runtime inspection can supply the same evidence.
Correct readback can conceal an unintended volume, and the declared configuration can differ from the running mount.

- **Basic** — Inspect the supplied instance and explain whether its mount covers the write path. Show instance ID, source, destination and write directory.
- **Intermediate** — Choose among mounts after a source change. Justify the active store with resolved paths, the live source and a keyed readback.
- **Advanced** — Reconcile conflicting declarations and live mounts across replacements. Align source history with instance IDs and readbacks and explain which missing data may still exist elsewhere.

### inspect-stored-state/join-records

Join records on the intended keys and verify the number of matches per source record.
Adopt the join gap. `pgadmin` and `psql` are interchangeable query clients.
A correct filter and plausible comparison can survive a dropped row and a duplicate that cancel in the total.

- **Basic** — Run a supplied join and explain the expected match count. Show the predicate, original keys and matching right-hand IDs for each key.
- **Intermediate** — Select the predicate for a changed population and justify the expected cardinality. Show the query and a per-key comparison that includes unmatched inputs.
- **Advanced** — Investigate missing or repeated matches despite an unchanged total. Show unmatched keys, duplicate groups and a revised query, identifying any ambiguous associations the data cannot resolve.

## Worked example — practice within existing activities

These are proposed substitutions within the [course budget](../constraints/con/course-workload.md).
Times are parent activity limits, counted once across indicators.
The variants are untested. If a variant overruns, drop it and record a repeat-practice gap before claiming coverage.
Protect setup recovery, independent attempts and scheduled checks.

- **Activation and runtime** — In [Lab 1 checkout and recovery](../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) (65 and 45 minutes), guide activation and compare lookup with the executing Python on the first vote. For the fresh-terminal retry, start outside the project with a host Python available. Have students choose the directory and distinguish host and project runtimes using the same vote. Use the retry itself for both decisions.
- **Process capture** — In [Lab 1 capture](../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) (15 minutes), guide the working switch, then leave adaptation to the missing script to the student. Reuse the two runs and replace copying the second invocation with choosing it.
- **Patch** — Guide the staged round trip in [Lab 1 compare](../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) (30 minutes). In [Lab 3 repair](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) (50 minutes), use the existing mount fix as the changed case. Have students choose working-tree-only application and compare both layers around the edit. This repeats forward application. A changed reversal with unrelated work still needs a separate trial.
- **Container and mount** — In [Lab 3 replacement](../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) (35 minutes), guide the restart and replacement and compare the live mount at `/backup` with writes to `/data`. In the same 50-minute repair above, leave the restart versus recreation decision open for the changed destination. Reuse the records–spare–records sequence to identify the active source at a fixed destination. Collect ID, start time, mount and lookup in one row per intervention.
- **Join** — In [Lecture 7 lookup](../../lectures/lecture-07/session.ncl#L97) (20 minutes), model matching voter IDs to account IDs, then have students predict and check matches for a second voter in the same result. In [Lab 7 join](../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) (15 minutes), use the saved two-poll rows after the initial ten-minute attempt. Ask for the predicate before showing the hint. Check one account per original poll–voter pair, including Ana in both polls, alongside the existing control comparison.

## Operation handoff

Use the [original audit](tool-procedures.md#review-of-scheduled-targets) for tool and operation identities.
The relationships below indicate intended use only.
**All new levels remain unresolved.** Keep these entries outside live references until the activity elicits the specified performance and evidence.
Preserve existing exact targets independently.
The [trial Basic bindings](tool-procedures.md#worked-example--comparing-the-two-reports) are hypothetical, including those for deferred procedures.

### Adopted procedures by operation

- [L1/shell-versus-host](../../lectures/lecture-01/session.ncl#L94) — `introduces` activation, runtime lookup and capture. Paths, diagnostic and immediate status model parts of each procedure. Verify the running version and separate stream records before mapping full performances.
- [1.1/checkout and 1.1/recover](../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) — `practises` runtime verification through executable paths, version and first vote at checkout, then activation through a fresh retry. Record a blocker or partner-only step as incomplete. Docker availability adds no procedure.
- [1.3/capture and 1.3/compare](../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) — `practises` paired stream and status capture, then patch handling. Keep Basic diff review. The staged diff, clean status and restored vote support the round trip but omit paired layer comparisons.
- [2.2/trace](../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) — `practises` reverse preflight only through parent comparison and the check result. [2.3/review](../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) executes the supplied reversal as support. Neither establishes independent preservation of edits.
- [3.3/restart-postgresql, replace-postgresql and compare-mount](../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) — `practises` lifecycle through identity and uptime changes in the first two operations and mount inspection through the destination mismatch in the third. The steps supply the intervention.
- [3.4/apply-mount-patch](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) — `requires` forward application. The destination diff omits preservation evidence. Keep this assumption separate from the proposed practice variant.
- [3.4/recreate-postgresql, save-locally-and-replace and save-and-replace-in-staging](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) — `practises` both lifecycle and mount inspection. Retain instance and mount readings for recreation and separate source sequences and readbacks for local and staging replacements. A lookup alone proves neither procedure.
- [C3.4/inspect-mount](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) — Potential `assesses` for collection only if the student obtains the live readings. Comparing supplied sources supports interpretation alone.
- [L7/join-accounts](../../lectures/lecture-07/session.ncl#L97) — Intended `introduces` for the voter-to-account predicate. Matching names and a whole competency reference leave multiplicity open.
- [7.2/join-accounts](../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) — Intended `practises` for joining. Keep Basic `compare-rows` for unchanged controls. The supplied query and saved rows leave key selection and per-key counts unverified. C7.2 comparison of saved rows adds no join assessment.

### Deferred procedures by operation

- **Defer `run-known-revision/connect-host`** — [4.1/connect-and-compare-checkout](../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) suggests `practises` through the assigned VM, requested revision and checkout ID. Keep checkout identification separate. A matching commit can mask the wrong host. Require a second destination choice with independently verified remote identity before adoption. Subsequent commands in the same session supply no repeat.
- **Defer `localize-reachability-failure/forward-viewer`** — [4.2/check-viewer-binding](../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) suggests `practises` through the private listener and tunnel response. [4.3/recheck-publication](../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) repeats the binding check and refresh only. Endpoint mapping can succeed with a prebuilt tunnel. Reserve a changed local port and inspect both tunnel endpoints on a fresh forward before adoption.
- **Defer `run-known-revision/update-checkout`** — [4.3/advance-checkout](../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) suggests `requires` through the binding diff and unchanged viewer configuration. Identifying the target commit can miss lost edits. Neither a guided safe update nor a changed checkout with local work is budgeted. Require starting and ending revisions, local diffs and evidence of preservation or a justified stop. Patch application alone need not move the checkout.
- **Defer `trace-behavior/capture-request`** — [7.2/capture-switch](../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) suggests `requires` through a preserved exchange with path, choice, status and response ID. Matching a saved ID misses capture failures. The first ten minutes protect an independent attempt. Locate earlier guided capture and a changed action amid competing requests before adoption. A later page refresh alone supplies neither.

Keep all other pilot fits and incidental inventory entries as reviewed.
A deferred prerequisite remains a preparation gap for TASK-192.
No trial supplies an entry requirement, passing minimum or individual attainment judgment.
