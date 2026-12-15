# Lab repositories and VM state

## Repository isolation

Publish each lab in a separate repository.
Each student forks that lab's repository and works in their own fork.
Every lab ships a complete, runnable version of Debugging Gym, including week 1.
The investigation focuses on selected features.
Start from a tested baseline and allow fixes between lab releases.
Record any deliberate fault and its expected symptom separately from baseline behavior.
Previous forks retain student work and review history.
A student can start any lab without completing the preceding one.

Separate repositories let instructors fix a published lab while preparing a later one.
The tradeoff is repeated setup for students and potential drift across copies for instructors.
A shared repository with branches would require students to select the correct starting branch and manage earlier changes on a protected main branch.

## Proposed instructor procedure

- Give each lab its own starting revision, patches, checks, configuration examples, seed data and setup instructions.
  Pin images and dependencies for each lab.
  A shared mutable image tag could otherwise change several labs at once.
- Check the complete baseline against the supplied regression suite.
  For a deliberately broken lab, confirm the intended symptom, check unaffected journeys and verify that the supplied repair restores expected behavior.
  Students only exercise the features needed for the lab.
- Test each release from a fresh fork and on a VM previously used for another lab.
  Confirm that the checker selects the intended lab and can distinguish a stale deployment.
- For a correction, identify the affected lab and starting revision.
  Test the correction against both a fresh checkout and an existing student branch.
  Publish instructions for existing forks, which do not receive updates automatically.
  Apply corrections to other labs only after checking their relevance separately.

## Environment responsibilities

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
   Remove lab containers, networks and volumes using the supplied cleanup procedure while preserving the provided system and access configuration.

There is no routine requirement to preserve deployments for reassessment.
In an exceptional case, instructors may ask a student to repeat the lab.
Explain why disposable seeded data makes this cleanup appropriate and what would change for a customer database.

## Scenario scripts (proposal)

Use the first recurring setup problem to teach why a script is useful.
Show the manual checks once, then let students inspect which commands the script runs and what a failed exit status means.

For the [mixed investigation structure](weeks.md#investigation-structure), first try shipping the intended defects together.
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
- If one investigation intentionally depends on another, state the dependency in the lab and verify the prerequisite directly.

Pilot by repeating activation, starting with a different scenario, interrupting setup between the code and seed steps, applying a manual fix and retrying with uncommitted work.
