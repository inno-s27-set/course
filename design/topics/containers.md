# Docker and containerization

Course staff provide Dockerfiles, Compose configurations and any necessary modifications as patches.
Students read configurations, predict their effects, diagnose failures, apply patches and verify behavior.
Independent configuration authoring and unaided edits are outside the assessed scope.

## Members

- [CONCEPT-001 · Container writable layer](../concepts/concept/CONCEPT-001.md)
- [CONCEPT-002 · Named volume](../concepts/concept/CONCEPT-002.md)
- [CONCEPT-003 · Bind mount](../concepts/concept/CONCEPT-003.md)
- [CONCEPT-005 · Published port](../concepts/concept/CONCEPT-005.md)
- [PRIN-001 · A container keeps its writable layer across restarts](../principles/prin/PRIN-001.md)
- [PRIN-002 · A replacement can reuse mounted data](../principles/prin/PRIN-002.md)
- [OP-015 · Inspect a running container](../operations/op/OP-015.md)

## Scope

Trace a release from build context through image, registry and running container.
Explain what can change when the container is replaced and what persists outside it.
Compare native deployment, virtual machines and containers using environment consistency, isolation and setup effort.
Compare Compose on one host with Kubernetes using multi-host scheduling and operational complexity.
Leave kernel namespaces, cgroups, storage drivers, detailed image optimization and orchestration internals outside SET.

See the [persistence plan](../weeks/WEEK-03/README.md#instructor-guide) for targeted recovery and the storage lab.

## Worked example

A submission survives a database container restart but disappears when the container is replaced.
Why did the restart give us false confidence?

[Inspecting the running container](../operations/op/OP-015.md) reveals a mismatch.
The database writes to `/data`, but the only mount, `records:/backup`, puts the [named volume](../concepts/concept/CONCEPT-002.md) at `/backup`.
The submission therefore lands in the [container’s writable layer](../concepts/concept/CONCEPT-001.md).

After a restart, the container ID stays the same and the submission is still readable.
That result is consistent with either storage location because [a restart preserves the writable layer](../principles/prin/PRIN-001.md).
A replacement has a new ID and a fresh writable layer, so the submission is gone.

The supplied patch mounts `records` at `/data`.
A fresh submission now survives replacement because the new container [reuses the same volume](../principles/prin/PRIN-002.md).
The patch cannot recover the submission from the discarded layer.

What if `/data` is a [bind mount](../concepts/concept/CONCEPT-003.md) and the replacement points to a different, empty host directory?
Does a missing submission prove deletion? Which directory would you check first, and why?

Practise the diagnosis in [EX-001 · Diagnose a lost submission and verify the repair](../exercises/ex/EX-001.md).

## Unscheduled proposals

Consider these ideas for setup, networking, integration, staging and cleanup.
Use quizzes for predictions and explanations.
Check tool operation during labs using a live demonstration or an observable result.

| Outcome | Bloom level | Lab task | Individual check |
| --- | --- | --- | --- |
| Explain images, containers, registries, tags and pinned versions | Understand | Match a running container to its image and the supplied configuration. | Given a newly published image, predict what happens to an already running container. |
| Explain the supplied Dockerfile, build context and layer caching | Understand | Compare two builds after changing an input via a patch. | Given the copied paths and build order, identify the first affected step and explain why. |
| Trace Compose services, environment variables, networks and ports | Analyze | Match a configured value to the running service and investigate the [staging connection failure](networking.md). | Given a changed mapping, select the endpoint for each client and justify the choice using supplied options. |
| Distinguish a bind mount, named volume and container writable layer | Analyze | Predict which seeded files survive container replacement, then check. | Given another mount configuration, identify what survives replacement and what is lost when a volume is removed. |
| Inspect health, logs and process state | Apply | Run the supplied health check, find a matching log entry and execute a diagnostic inside a container that includes a shell. | Show the selected service and the observation that explains its status. |
| Inspect CPU, memory and disk use | Apply | Inspect the staging workload and disk usage on the VM. | Locate the largest consumer of a specified resource in the running example. |
| Explain automated cleanup | Understand | Inspect the [deployment script’s cleanup report](../delivery/lab-lifecycle.md#vm-lifecycle). | Predict which resources remain when a previous grade cannot be confirmed. |
