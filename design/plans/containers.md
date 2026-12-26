# Docker and containerization

Student reading and examples in [Where containers store data](../../wiki/containers/storage.md).
Worked investigation in [Data loss after redeployment](../../wiki/examples/data-loss-after-redeployment.md).

Course staff provide Dockerfiles, Compose configurations and any necessary modifications as patches.
Students read configurations, predict their effects, diagnose failures, apply patches and verify behavior.
Independent configuration authoring and unaided edits are outside the assessed scope.

## Scope

Trace a release from build context through image, registry and running container.
Explain what can change when the container is replaced and what persists outside it.
Compare native deployment, virtual machines and containers using environment consistency, isolation and setup effort.
Compare Compose on one host with Kubernetes using multi-host scheduling and operational complexity.
Leave kernel namespaces, cgroups, storage drivers, detailed image optimization and orchestration internals outside SET.

See the [persistence plan](plan/PLAN-03/README.md#instructor-guide) for targeted recovery and the storage lab.

## Worked example

A vote survives a database container restart but disappears when the container is replaced.
Why did the restart give us false confidence?

Inspecting the running container reveals a mismatch.
The database writes to `/data`, but the only mount, `records:/backup`, puts the [named volume](../../wiki/containers/storage.md#named-volume) at `/backup`.
The vote therefore lands in the [container’s writable layer](../../wiki/containers/storage.md#container-writable-layer).

After a restart, the container ID stays the same and the vote is still readable.
That result is consistent with either storage location because [a restart preserves the writable layer](../../wiki/containers/storage.md#restart-preserves-writable-layer).
A replacement has a new ID and a fresh writable layer, so the vote is gone.

The supplied patch mounts `records` at `/data`.
A fresh vote now survives replacement because the new container [reuses the same volume](../../wiki/containers/storage.md#replacement-reuses-mounted-data).
The patch cannot recover the vote from the discarded layer.

What if `/data` is a [bind mount](../../wiki/containers/storage.md#bind-mount) and the replacement points to a different, empty host directory?
Does a missing vote prove deletion?
Which directory would you check first, and why?

Practise the diagnosis in [Compare restart and replacement](plan/PLAN-03/brief.md#exlab-03ex-03).

## Unscheduled proposals

Consider these ideas for setup, networking, integration, staging and cleanup.
Use quizzes for predictions and explanations.
Check tool operation during labs using a live demonstration or an observable result.

| Outcome                                                             | Bloom level | Lab task                                                                                                                    | Individual check                                                                                                 |
| ------------------------------------------------------------------- | ----------- | --------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Explain images, containers, registries, tags and pinned versions    | Understand  | Match a running container to its image and the supplied configuration.                                                      | Given a newly published image, predict what happens to an already running container.                             |
| Explain the supplied Dockerfile, build context and layer caching    | Understand  | Compare two builds after changing an input via a patch.                                                                     | Given the copied paths and build order, identify the first affected step and explain why.                        |
| Trace Compose services, environment variables, networks and ports   | Analyze     | Match a configured value to the running service and investigate the [staging connection failure](networking.md).            | Given a changed mapping, select the endpoint for each client and justify the choice using supplied options.      |
| Distinguish a bind mount, named volume and container writable layer | Analyze     | Predict which seeded files survive container replacement, then check.                                                       | Given another mount configuration, identify what survives replacement and what is lost when a volume is removed. |
| Inspect health, logs and process state                              | Apply       | Run the supplied health check, find a matching log entry and execute a diagnostic inside a container that includes a shell. | Show the selected service and the observation that explains its status.                                          |
| Inspect CPU, memory and disk use                                    | Apply       | Inspect the staging workload and disk usage on the VM.                                                                      | Locate the largest consumer of a specified resource in the running example.                                      |
| Explain automated cleanup                                           | Understand  | Inspect the [deployment script’s cleanup report](../delivery/lab-lifecycle.md#vm-lifecycle).                                | Predict which resources remain when a previous grade cannot be confirmed.                                        |
