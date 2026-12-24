# Lab repositories and VM state

## Repository isolation

Use `lab-NN` for the lab ID and private source directory, where `NN` is the two-digit [week number](../constraints/con/CON-006.md).
When publishing a lab, use a separate repository named `inno-s27-set/inno-s27-set-lab-NN` so student forks retain the course and semester.
Each student forks that lab's repository and works in their own fork.
Each lab ships a runnable version of the code needed for that investigation.
Record each [exercise ID](../helpers/README.md#schedule-an-exercise) and directory alongside the release revisions.
Identify the baseline and any patches needed to reproduce each exercise in that directory.
Include only the layers the investigation needs.
Start from a tested baseline and allow fixes between lab releases.
Record any deliberate fault and its expected symptom separately from baseline behavior.
Previous forks retain student work and review history.
A student can start any lab without completing the preceding one.

Separate published repositories let instructors fix a published lab while preparing a later one.
The tradeoff is repeated setup for students and potential drift across copies for instructors.
A shared student repository with branches would require students to select the correct starting branch and manage earlier changes on a protected main branch.

## Prepare and publish a lab

Follow [CDR-010](../course-decisions/cdr/CDR-010.md).
Use the [instructor checkout](../../labs.md#instructor-checkout) to prepare each lab.

1. Keep every file the investigation needs inside its lab directory.
   Follow the [exercise layout](../../labs.md#exercise-layout) for exercise instructions and optional patches.
2. Prepare the files in that directory and verify working behavior before introducing faults.
3. If a correction also applies elsewhere, [copy it selectively](../../labs.md#selective-corrections) into each affected lab.
   Recheck each affected exercise against its own requirements and expected symptoms.
4. Verify that the private directory and published destination follow the [repository naming convention](#repository-isolation) for the same week.
   When publishing, export only student materials into a standalone repository with one initial commit.
   For labs with Nickel specs, [stage the generated instructions and reviewed files](../../labs.md#generate-and-stage-student-instructions) in a fresh directory.
   For exercises that require Git history, construct the commits students need to inspect.
   Include the working source, deliberate fault changes and every candidate repair together. Students may inspect all diffs from the start, including during supervised work.
   Exclude private development history, staff verdicts and marking notes from every published revision.
   Before publishing, run the [patch sequence](../../labs.md#switching-candidates) from the staged student repository root for each exercise that supplies patches.
   Verify that the change applies to the working baseline and reproduces the intended fault.
   Apply each candidate separately and confirm that reversing it restores the exact changed files.
   Finally, reverse the change and verify that the original files and baseline behavior are restored.
5. Keep a private release record with the lab ID, course revision, private repository, directory and exact commit, destination repository and published commit.
   Preserve the source revisions so another instructor can reproduce the export.
   Release tags are optional. If used, name them `lab-NN/v1`, `lab-NN/v2` and so on.
   Publish corrections as new commits and record each new source and published revision, preserving the original starting point for existing forks.

## Proposed instructor procedure

- Give each lab its own starting revision, patches, checks, configuration examples, seed data and setup instructions.
  Publish the [complete checks and scoring rules](../assessment/assessment.md#checker-transparency) and verify that the official run uses the same version.
  Pin images and dependencies for each lab.
  A shared mutable image tag could otherwise change several labs at once.
- Check the complete baseline against the supplied regression suite.
  For a deliberately broken lab, confirm the intended symptom, check unaffected journeys and verify that the supplied repair restores expected behavior.
  Start each candidate from the same faulty code, configuration and seed data.
  Reuse the checkout only if you can verify that all three have been restored. Otherwise use a fresh copy with a fresh seed.
  Verify the active faults, initial records and target before replaying identical inputs. Record actual results against each requirement, even for a patch that simply undoes a change.
  Test reset with a modified student checkout. Restore only disposable scenario data and use a fresh copy if switching code could overwrite edits. Confirm the original edits and saved evidence survive.
- Test each release from a fresh fork and on a VM previously used for another lab.
  Confirm that the checker selects the intended lab and can distinguish a stale deployment.
- For a correction, identify the affected lab and starting revision.
  Test the correction against both a fresh checkout and an existing student branch.
  Publish instructions for existing forks, which do not receive updates automatically.
  Apply corrections to other labs only after checking their relevance separately.

## Environment responsibilities

Activate the project environment with the supplied Nix shell.
Set up [direnv](../tools/tool/TOOL-022.md) once per shell and review each checkout’s environment file before allowing it.

| Environment | Purpose | Course provision and student activity |
| --- | --- | --- |
| Linux or macOS laptop | Development | Students follow project instructions to install host prerequisites such as Docker, activate the project tools and run the development instance. The provided Nix devShell supplies package managers including `uv` and `pnpm`. |
| GitHub Actions | Integration | Build and test the change. |
| University VM | Staging | The course provides NixOS. Students use the VM for staging and automated assessment. |

SET has no production environment.
Development instructions assume Linux or macOS.
For Windows users, strongly recommend dual boot with native Linux to reduce the risk of performance problems.
WSL is allowed.
Keep WSL checkouts in the Linux filesystem, for example under `~/projects`, to avoid cross-filesystem overhead.
See [Microsoft's WSL filesystem guidance](https://learn.microsoft.com/en-us/windows/wsl/filesystems#file-storage-and-performance-across-file-systems).

## Development environment outcomes

Students set up a project from its instructions using the supplied configuration.
They need no experience authoring Nix expressions.

| Outcome | Revised Bloom level | Lab and individual check |
| --- | --- | --- |
| Explain the roles of host tools, the devShell and project dependencies. | Understand | Trace Docker, a package manager and a library to their respective setup steps. Given a missing tool, identify which step supplies it. |
| Explain the purpose of manifests, lockfiles and version pinning. | Understand | Locate a declared dependency and its resolved version. In a quiz, explain which file answers each question. |
| Activate the devShell and install project dependencies. | Apply | Enter the supplied shell, check tool versions and use `uv` and `pnpm` with the supplied project files. Demonstrate setup from a fresh terminal. |
| Compare a supplied shell with installing the tools directly on the host. | Analyze | Given two projects needing different tool versions, compare setup effort and version isolation. Include the cost of installing and learning Nix. |

## Proposed setup exercise and individual check

- Apply — From a fresh checkout, follow the project's instructions, check required tool versions and run a local smoke test.
  A TA asks the student to repeat the check from a new terminal and show which executable the shell selects.
- Analyze — Given a local startup failure, distinguish an inactive project environment from an unavailable host service.
  Provide one case where a project tool is missing from the current shell and another where the Docker client runs but the daemon is stopped.
  In the quiz, ask which observation distinguishes the two cases.
- Understand — Explain why a successful integration build leaves the state of the laptop and staging VM unknown.
  Give students a passing CI run and ask what evidence would establish that the same revision is running on staging.

## VM lifecycle

1. Start a lab from its pinned inputs, configuration and seed data.
   A previous lab's running database is never a prerequisite.
2. For staging tasks, verify the intended version and initial state.
   Run the automated assessment and confirm that the result has been recorded outside the VM before cleanup.
3. Treat all lab artifacts on the VM as disposable.
   Students can keep non-sensitive work they want to retain in their fork.
   The deployment script stops the previous course project when switching labs.
   It removes obsolete lab containers, networks and volumes only after confirming the previous result outside the VM.
   If confirmation is unavailable, retain the stopped project and its data and continue if resources permit.
   Preserve the provided system, access configuration and unrelated resources.
   Students do not need to clean the VM before class.

Provide working staging VMs during the [lab reassessment window](../assessment/assessment.md#reassessment-below-the-lab-minimum).
There is no routine requirement to preserve deployments for reassessment.
For [lab resubmissions](../assessment/assessment.md#lab-resubmissions-for-an-overall-shortfall), students can redeploy from their forks if the original deployments have been removed.
In an exceptional case, instructors may ask a student to repeat the lab.
Explain why disposable seeded data makes this cleanup appropriate and what would change for a customer database.

## Repeatable staging deployment (proposal)

One student operates one active lab on the VM.
Identify the target by assigned VM, lab, fork and exact commit.
Give each lab its own Compose project, checkout and data volumes.
Use course-managed resource names and ownership metadata to distinguish them from unrelated resources.
A forgotten cleanup must never make last week's database the starting point for this week.

Provide three operations in every staging lab.

- **Status** inspects the VM without changing it.
  Show the requested and observed lab, checkout, running build if identifiable, required services, data version and VM-local readiness.
  Check the external route through Caddy separately from the laptop.
  Report which observations were unavailable.
- **Deploy** checks access, disk space, port ownership and local edits on the VM before making changes.
  Serialize deployments per VM.
  Verify the [student checkout](../topics/integration.md#getting-the-script-onto-a-basic-vm) and build the requested commit, initialize missing data once, start or update all required services and wait a bounded time for readiness.
  Report the staging URL for the laptop check and identify the first failed step, evidence and recovery action.
  Repeating the same command must preserve current lab data and converge on the same running services.
- **Reset** explicitly recreates only the named lab's disposable data after showing what will be lost.
  Keep reset separate from retry and from cleanup of assessed labs.
  Never discard edits or run a global Docker cleanup.

### Release tests on the student VM

Run each case on the two-CPU, 4 GB VM using the same command students receive.
Check both the resulting state and what the student sees.

| Starting state | Expected result |
| --- | --- |
| Basic VM with no checkout | Follow the student clone instructions, start the requested lab, seed once and pass its readiness check. |
| Stale or modified checkout | Explain the mismatch before affecting running services. Preserve local changes. |
| Previous lab still running | Stop the identified course project automatically. Switch labs without reusing its data. |
| Previous assessment pending or unreachable | Retain the old project and data. If disk space is insufficient, report the blocker without deleting them. |
| Previous assessment confirmed | Remove only obsolete resources owned by the assessed lab. Verify the active lab and unrelated resources remain intact. |
| Wrong project owns the port or disk space is insufficient | Identify the blocker and stop before changing unrelated resources. |
| Checkout updated but containers absent, stopped or stale | Start or replace the affected services and check the running version. |
| Connection lost during deployment | Inspect status on reconnect. Retry after the active deployment finishes or exits. |
| Seed interrupted halfway | Roll back or resume a verified seed step. If state is ambiguous, stop and explain the explicit reset option. |
| Correct lab already running | Repeat deployment twice and verify unchanged records, one service set and the same response. |
| Deploy A, then submit B with only designated report changes | Accept the deployment and grade the report at B. |
| Submit a report and a Compose change together | Block dependent checks until redeployed, even if the old build responds successfully. |
| Submit A, then deploy a different application revision B before the checker starts | Show expected A and observed B. Block dependent staging checks and inspect the report at A. |
| Deliberately broken exercise | Verify the documented starting symptom separately from general service readiness. Leave the repair to the student. |

For week 4 a successful VM-local check and failed laptop request are the intended initial observations.
Show both results and distinguish a reproduced exercise from a completed repair.
The [assessment checker](../assessment/assessment.md) independently tests the required end state.
If build identity is unavailable, follow the [limits on revision claims](../topics/integration.md).

## Scenario scripts (proposal)

Use the first recurring setup problem to teach why a script is useful.
Show the manual checks once, then let students inspect which commands the script runs and what a failed exit status means.

Within a single task using the [mixed investigation structure](../curriculum/weeks.md#investigation-structure), first try shipping the intended defects together.
Use one cumulative branch where repairs are compatible and check each transition separately.
Reserve scenario switching for cases that need conflicting starting states.
For several independent investigations, identify the starting revision and seed data for each.
Use separate topic branches from the named starting revision when an earlier repair would affect the next investigation.
A script must not silently move a student's branch or discard changes.
Test the PR workflow before using independent branches that merge back into the same main branch.

- A status command reports the working directory, current revision, intended target, scenario and checks that remain unsatisfied.
- Activation checks its prerequisites before changing files or data.
  Repeating an already successful activation reports the active state without applying a patch twice.
  Refuse incompatible states with a specific explanation and a recovery step.
- Verification inspects observable behavior.
  It must detect a student who applied the repair manually, even if a status file still says the defect is active.
- If interrupted, report which checks passed and which state needs recovery.
  Rebuild only disposable scenario data when requested.
  Preserve student edits and unrelated resources.
- If one step depends on another within a task, state the dependency and verify the prerequisite directly.

Test recovery by repeating activation, starting with a different scenario, interrupting setup between the code and seed steps, applying a manual fix and retrying with uncommitted work.
