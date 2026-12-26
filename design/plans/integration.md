# Continuous integration and staging deployment

Student reading and examples in [Continuous integration and deployment](../../wiki/integration.md).
Worked investigation in [A passing test and an old download](../../wiki/examples/stale-release.md).

## Worked example

In the proposed [release comparison](#proposal--compare-a-passing-run-with-a-running-build), the intended commit is `b2` (IDs abbreviated).
The run for `b2` is green.
Its test report names the changed-vote case and shows that it passed.
The VM checkout also reads `b2`.
If the release succeeded, what should the application report?

Probe the running service on VM loopback before testing the external route.
Expect `b2`.
Suppose the probe returns `a1`, the previous release.
The checkout advanced while the service continued to serve the old build.
Deploy the clean `b2` checkout and confirm that the probe now returns `b2`.
To check behavior separately, change the same voter’s choice on the same poll and verify that the new choice replaces the old one.
Matching revisions establish which source was built.
They leave differences in configuration and data open.

What if the probe returns no revision?
Record identity as unresolved and obtain a build identifier before blaming the tested change.
If the green run only checked formatting, even a matching build leaves vote behavior untested.

[Week 4](plan/PLAN-04/README.md#instructor-guide) guides deployment in [`OUT@PLAN-04//verify-build`](plan/PLAN-04/outcomes.ncl) and samples it in the build demonstration.
[The staging investigation](plan/PLAN-04/brief.md#exlab-04ex-03) assumes deployment during the route retest.
Check the intended revision again after the patch.
The workflow comparison is an extension.
[Week 2](plan/PLAN-02/README.md) uses a results link repair.

## Teaching notes

GitHub Actions builds and tests the change.
Students connect to their NixOS staging VM over SSH, pull the source from their own fork and run Docker Compose there.
The university network may require a VPN, and connectivity from hosted runners is unreliable.
Keep the integration workflow independent of VM reachability.
Students perform the release step and must check which revision reached staging.

## Early staging exercises (proposal)

Use the same student-run command in weeks 2 and 3.
Show the selected fork, commit, staging URL and smoke result.
Provide the exact invocation in each guide and check VM access before the first build.
Guide the SSH login in week 2.
Reserve detailed SSH, Compose startup and network diagnosis for week 4.

### Getting the script onto a basic VM

Ship the script in each lab repository.
Students clone their fork on the laptop for development and separately on the VM for staging.
Students authenticate to GitHub on their laptop for pushes and reviews.
SSH authenticates the student to the VM.
The VM reads the public fork over HTTPS without GitHub credentials.
Use the public clone URL even if the laptop uses an SSH remote.
The following proposed commands use an example SSH alias and repository name.
Use the actual fork URL in each guide.

From the laptop, connect with `ssh staging`.
In the VM shell, run the following once per lab, substituting the student's GitHub login for `YOUR_LOGIN`.

```sh
mkdir -p ~/set
cd ~/set
git clone --branch main https://github.com/YOUR_LOGIN/set-lab-02.git lab-02
cd lab-02
./lab deploy
```

After merging the fix on GitHub, return to the VM shell.

```sh
cd ~/set/lab-02
git pull --ff-only origin main
./lab deploy
```

Keep Git visible in week 2 so students can distinguish updating files from replacing a running service.
Before pulling, confirm the expected fork, a clean checkout and the main branch.
If the directory exists, inspect it with `git remote -v` and `git status` before reusing it.
If the directory is incomplete or points elsewhere, preserve it and resolve the mismatch before deploying.

The proposed deploy command checks lab identity, expected fork and branch, rejects local changes and fetches the remote main revision.
If the checkout differs, report both commits and stop before touching running services.
Build the verified local commit and report the URL and VM-local smoke result.
Students open the URL from the laptop for the external check.
A course checker verifies the expected fork and behavior independently.
After deployment, students may commit changes confined to [designated report paths](../assessment/assessment.md#matching-a-deployment-to-a-submission) and submit without another deployment.

### Week 2 — The teacher still sees the old page

A teacher follows the results link for closed poll 17 and sees poll 18.
Supply two closed polls with different tallies and a small link correction in a visible patch.

1. Deploy the starting revision of the student's fork during setup.
   Reproduce the wrong destination on staging.
2. Apply the patch on a branch, inspect its diff and check both links locally.
   Review the CI result, obtain partner approval and merge.
3. Reload staging before deploying.
   The link still leads to the wrong poll even though the fix is on main.
   Compare the merged commit with the revision reported by the deployment command.
4. Deploy the merged revision and follow both links again.
   Verify that each leads to the expected poll ID and tally.

The checker follows both links on staging and compares their targets with the fixture.
Verify the [running revision](../assessment/assessment.md#matching-a-deployment-to-a-submission) before crediting these results to the submitted commit.
This exercise needs two builds within the lab budget.
Measure SSH login, cloning and both builds on a basic VM.
If setup overruns, reduce build time or simplify the exercise while retaining both student deployments.

### Week 3 — Will a vote survive replacement?

Use the [local recovery and persistence exercise](plan/PLAN-03/README.md#instructor-guide) to diagnose the mount and test the patch.
Deploy the merged fix and check it against a fresh record on staging.
Use a supplied operation to replace just the disposable database container while preserving named volumes.
Check that its container ID changed and retrieve the same vote by poll, voter and choice.
Restarting the existing container or finding a seeded row would leave persistence untested.

The checker verifies the declared and active mount and the survival of its own unique record across replacement.
Use a disposable fixture isolated from student work for that check.
Time the replacement and readiness wait on the student VM.
Routine deployment may leave an unchanged container running, so keep replacement a separate explicit operation.

## Lecture

Draw the path from the student's branch to a pull request, a workflow run, a merge and a staging checkout.
Distinguish continuous integration, continuous delivery and continuous deployment by what the pipeline verifies, prepares and releases.
Compare manual deployment from source with pulling a prebuilt image and deploying from CI.
Use network reachability, build repeatability and manual effort as criteria.
The course supplies workflow files and patches.
Students read and troubleshoot the configuration.

## Proposed practice and checks

| Outcome                                     | Bloom level | Lab practice                                                                                                                  | Individual evidence                                                                                         |
| ------------------------------------------- | ----------- | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Explain workflow structure and triggers     | Understand  | Map a YAML excerpt to the event, runner, jobs and steps in a run.                                                             | Given a branch filter and two events, predict which starts a run.                                           |
| Trace job dependencies and failures         | Analyze     | Locate the first failed step and identify skipped jobs.                                                                       | Interpret a changed log and distinguish failure from a job that never ran.                                  |
| Explain environment variables and secrets   | Understand  | Compare a local configuration with names available to CI without displaying secret values.                                    | Identify which missing setting explains a supplied diagnostic and how to check its presence safely.         |
| Run builds and tests and retrieve artifacts | Apply       | Trigger a supplied workflow with inputs and inspect its test report.                                                          | Show the run, selected input, revision and matching report.                                                 |
| Explain cache behavior                      | Understand  | Compare a cache hit and miss in supplied logs.                                                                                | Predict the effect of a cache key that omits a changed dependency lockfile.                                 |
| Require CI checks on a protected branch     | Apply       | Add a known check to the fork's rules and inspect a blocked PR.                                                               | Show that a peer approval alone cannot satisfy a failing required check.                                    |
| Deploy and verify a revision                | Apply       | Pull the selected revision on staging, build and start services with the supplied Compose instructions and run a smoke check. | Compare the expected revision with the running application's version and demonstrate the expected behavior. |

## Proposed investigation — CI passes but staging still shows the bug

Prepare a staging instance running an earlier version.
Give students a passing workflow for a newer revision and the intended staging behavior.
Ask which evidence distinguishes a regression from a stale deployment.

1. Check the workflow's revision and the intended deployment revision.
   A PR test run can refer to a different commit from the merged branch.
2. Compare the VM checkout and running service with the intended revision.
   Updating a checkout alone does not replace a running container.
3. Follow the supplied deployment procedure and repeat the version and behavior checks.

Each staging lab must expose the revision of the running build for assessment.
For example, populate image metadata at build time and inspect the image used by the running application container.
Test the workflow in a student fork, including required check names, triggers and manual dispatch.

## Proposal — Compare a passing run with a running build

Retain for [CI interpretation](../competencies/cmp/interpret-ci-run.md) and [runtime verification](../competencies/cmp/verify-deployment.md).
A merge alone leaves both the executed test and running revision unknown.

Proposed exercise.
Decide whether staging serves the revision whose vote test passed.
Report the run, checkout and runtime IDs separately.

### Practise

Inspect the run for the exact test and commit, then deploy and verify the selected revision.

### Required capabilities

Compare two successful runs on a student fork.
Expose each commit and executed steps so a named test can run in one and be skipped in the other.
Advance only the checkout and confirm the service still reports the old build until redeployment, then the new one.
The [pilot application](../delivery/full-pilot.md) lacks a running build and vote test.
Verify the [VM identity probe and fork log access](../delivery/full-pilot.md#release-comparison) before scheduling.

### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.
Deploy from the assigned VM on the [university network](../constraints/con/deployment-access.md).
Keep the workflow independent of VM access.
