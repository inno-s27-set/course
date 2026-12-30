# Verify a release on staging

Use these Lecture Polls cases to rehearse investigations and prepare fixtures.
Check the [weekly plans](../plans/README.md) for scheduled operations and individual checks.
Proposals and changed cases here carry no additional teaching time or assessment credit.

- [Match a passing run to the deployed revision](#match-a-passing-run-to-the-deployed-revision)
- [Check what survives container replacement](#check-what-survives-container-replacement)
- [Locate a failed connection from the laptop](#locate-a-failed-connection-from-the-laptop)

## Match a passing run to the deployed revision

Student reading and examples in [Continuous integration and deployment](../../wiki/integration.md).
Worked investigation in [A passing test and an old download](../../wiki/examples/stale-release.md).

### Worked example — Match a passing run to the deployed revision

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

[Week 4](../plans/plan/PLAN-04/activities.md#activity-schedule) guides deployment and revision verification and samples it in the build demonstration.
[The staging investigation](../plans/plan/PLAN-04/brief.md#exlab-04ex-03) assumes deployment during the route retest.
Check the intended revision again after the patch.
The workflow comparison is an extension.
[Week 2](../plans/plan/PLAN-02/README.md) uses a results link repair.

### Teaching notes

GitHub Actions builds and tests the change.
Students connect to their NixOS staging VM over SSH, pull the source from their own fork and run Docker Compose there.
The university network may require a VPN, and connectivity from hosted runners is unreliable.
Keep the integration workflow independent of VM reachability.
Students perform the release step and must check which revision reached staging.

### Early staging exercises (proposal)

Use the same student-run command in weeks 2 and 3.
Show the selected fork, commit, staging URL and smoke result.
Provide the exact invocation in each guide and check VM access before the first build.
Guide the SSH login in week 2.
Reserve detailed SSH, Compose startup and network diagnosis for week 4.

#### Getting the script onto a basic VM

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

#### Week 2 — The teacher still sees the old page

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

#### Week 3 — Will a vote survive replacement?

Use the [local recovery and persistence exercise](../plans/plan/PLAN-03/activities.md#activity-schedule) to diagnose the mount and test the patch.
Deploy the merged fix and check it against a fresh record on staging.
Use a supplied operation to replace just the disposable database container while preserving named volumes.
Check that its container ID changed and retrieve the same vote by poll, voter and choice.
Restarting the existing container or finding a seeded row would leave persistence untested.

The checker verifies the declared and active mount and the survival of its own unique record across replacement.
Use a disposable fixture isolated from student work for that check.
Time the replacement and readiness wait on the student VM.
Routine deployment may leave an unchanged container running, so keep replacement a separate explicit operation.

### Proposed investigation — CI passes but staging still shows the bug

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

### Proposal — Compare a passing run with a running build

Retain for [CI interpretation](../competencies/cmp/interpret-ci-run.md) and [runtime verification](../competencies/cmp/verify-deployment.md).
A merge alone leaves both the executed test and running revision unknown.

Proposed exercise.
Decide whether staging serves the revision whose vote test passed.
Report the run, checkout and runtime IDs separately.

#### Practise

Inspect the run for the exact test and commit, then deploy and verify the selected revision.

#### Required capabilities

Compare two successful runs on a student fork.
Expose each commit and executed steps so a named test can run in one and be skipped in the other.
Advance only the checkout and confirm the service still reports the old build until redeployment, then the new one.
The [pilot application](../delivery/full-pilot.md) lacks a running build and vote test.
Verify the [VM identity probe and fork log access](../delivery/full-pilot.md#release-comparison) before scheduling.

#### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.
Deploy from the assigned VM on the [university network](../constraints/con/deployment-access.md).
Keep the workflow independent of VM access.

## Check what survives container replacement

Student reading and examples in [Where containers store data](../../wiki/containers/storage.md).
Worked investigation in [Data loss after redeployment](../../wiki/examples/data-loss-after-redeployment.md).

Course staff provide Dockerfiles, Compose configurations and any necessary modifications as patches.
Students read configurations, predict their effects, diagnose failures, apply patches and verify behavior.
Independent configuration authoring and unaided edits are outside the assessed scope.

See the [persistence plan](../plans/plan/PLAN-03/activities.md#activity-schedule) for targeted recovery and the storage lab.

### Worked example — Check what survives container replacement

A vote survives a database container restart but disappears when the container is replaced.
Why did the restart give us false confidence?

Inspecting the running container reveals a mismatch.
PostgreSQL reports `/data` as its data directory.
The [named volume](../../wiki/containers/storage.md#named-volume) `records` is mounted at `/backup`.
The initialization script and the image’s default volume also appear in the inspection output.
None of these [mounts](../../wiki/containers/storage.md#container-mount) covers `/data`.
The vote therefore lands in the [container’s writable layer](../../wiki/containers/storage.md#container-writable-layer).

After a restart, the container ID stays the same and the vote is still readable.
That result is consistent with either storage location because [a restart preserves the writable layer](../../wiki/containers/storage.md#restart-preserves-writable-layer).
The replacement uses the same image but has a new container ID and a fresh writable layer.
The logs show PostgreSQL accepting connections.
A lookup for Ada in poll 31 returns `absent` with exit 0.
With PostgreSQL stopped, the same lookup exits 2.
Only the successful read establishes that the vote is missing.

The supplied patch mounts `records` at `/data`.
A fresh vote now survives replacement because the new container [reuses the same volume](../../wiki/containers/storage.md#replacement-reuses-mounted-data).
The patch cannot recover the vote from the discarded layer.
Switch to an empty volume at the same destination and the fresh vote disappears from view.
Reattach `records` and the vote returns without another save.

What if `/data` is a [bind mount](../../wiki/containers/storage.md#bind-mount) and the replacement points to a different, empty host directory?
Does a missing vote prove deletion?
Which directory would you check first, and why?

Practise the diagnosis in [Compare restart and replacement](../plans/plan/PLAN-03/brief.md#exlab-03ex-03).

## Locate a failed connection from the laptop

Student reading and examples in [Connecting to a container](../../wiki/networking.md).
Worked investigation in [A forecast only the VM can reach](../../wiki/examples/unreachable-forecast.md).

Students access staging by VM IP address and port.
The course supplies no staging domain.
Use the scheme specified in the lab.
Domain registration, DNS administration and certificate provisioning are outside the exercise.

### Scope

Draw the laptop, staging VM and containers separately.
Trace one request from the browser to a published port and then to a listening service.
At each step identify the client, destination and what `localhost` means there.
Compare a loopback-only binding with a binding on all IPv4 interfaces.
Explain the tradeoff between reachability and exposure.
Leave subnet arithmetic, routing protocols, packet layouts, TCP internals and TLS handshakes outside SET.

### Worked example — Locate a failed connection from the laptop

The laptop needs to reach the API directly at the staging VM’s assigned IP on port 8080.
A teammate opens an SSH shell, gets a successful response from `127.0.0.1:8080` and declares the release ready.
Which part of the route did that test cover?

The [loopback address](../../wiki/networking.md#loopback-address) belongs to the VM in that shell.
Caddy forwards the request to the application, where a matching event appears.
Use a direct HTTP connection with no client proxy.
Configure Caddy to route both host addresses to the same upstream.
Keep the method, API path and port fixed and compare three requests.

| Client | Destination on port 8080 | Before the patch  | After the patch   |
| ------ | ------------------------ | ----------------- | ----------------- |
| VM     | VM loopback              | Expected response | Expected response |
| VM     | Assigned VM IP           | No connection     | Expected response |
| Laptop | Assigned VM IP           | No connection     | Expected response |

The second request fails without crossing the laptop’s network path.
The running [port mapping](../../wiki/networking.md#published-port) explains both failures.
Caddy’s only publication is `127.0.0.1:8080:80`, so [neither request to the assigned IP can use it](../../wiki/networking.md#loopback-only-publication).
An empty log view alone would leave several explanations open, including a delayed event.

The patch adds a publication on the assigned VM IP while retaining the loopback mapping.
After redeployment, each response includes the expected poll ID and each request produces a distinct application event.
A generic HTTP 200 from Caddy would establish only that the proxy answered.
The log viewer stays on loopback behind its own SSH tunnel.

What if the VM already gets the expected response at its assigned IP before the patch, but the laptop still times out?
Which explanation can you rule out, and what would you check next?

Practise the comparison in [Trace the unreachable request](../plans/plan/PLAN-04/brief.md#exlab-04ex-02).
See the [Week 4 TA guide](../../labs/lab-04/TA.md) for the prepared checks.

### Proposed individual checks

Move the client into a container and ask which address now reaches the API.
For a port conflict, have the student identify the existing listener before choosing a repair.

### Staging access paths

Use Caddy as the HTTP reverse proxy for the frontend, API and Swagger on the VM IP and port.
Keep administrative and database ports off the university network.

Proposed lab layout with example ports:

- Publish pgAdmin and OpenObserve to VM loopback only.
  From the laptop, run `ssh -N -L 127.0.0.1:15050:127.0.0.1:5050 -L 127.0.0.1:15080:127.0.0.1:5080 student@<vm-ip>`.
  Open `http://127.0.0.1:15050` and `http://127.0.0.1:15080` on the laptop while SSH is connected.
  Adapt the account and ports to the release.
- Keep PostgreSQL on the Compose network.
  Configure pgAdmin to connect using the database service name.
  For terminal access, SSH to the VM and run the supplied psql command inside the database container.
  A host-side client can use VM localhost only if a database listener is exposed there.

Ask which machine each loopback address refers to.
An ordinary remote shell changes where terminal commands execute.
A laptop browser still connects from the laptop unless a port is forwarded.
Inside pgAdmin's container, localhost refers to that container.
