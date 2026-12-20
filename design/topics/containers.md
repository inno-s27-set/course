# Docker and containerization

Course staff provide Dockerfiles, Compose configurations and any necessary modifications as patches.
Students read configurations, predict their effects, diagnose failures, apply patches and verify behavior.
Independent configuration authoring and unaided edits are outside the assessed scope.

## Lecture

Trace a release from build context through image, registry and running container.
Explain what can change when the container is replaced and what persists outside it.
Compare native deployment, virtual machines and containers using environment consistency, isolation and setup effort.
Compare Compose on one host with Kubernetes using multi-host scheduling and operational complexity.
Leave kernel namespaces, cgroups, storage drivers, detailed image optimization and orchestration internals outside SET.

## Practice and assessment

Spread these examples across setup, networking, integration, staging and cleanup.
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
| Recover one service | Apply | Locate the unresponsive application service and recover it while leaving PostgreSQL running. | Show a successful request and verify that the database container stayed up and the record survived. |
| Explain automated cleanup | Understand | Inspect the [deployment script’s cleanup report](../delivery/lab-lifecycle.md#vm-lifecycle). | Predict which resources remain when a previous grade cannot be confirmed. |

## Targeted recovery in week 3

Use the restart step of the persistence investigation for a proposed 15-minute exercise.
Give students a disposable application instance with a transient hang that clears on restart.
The database is healthy.
Use the wiki for syntax and ask each student to operate their own instance.

1. Reproduce the timeout, identify the project and service with `docker compose ps` and inspect recent service logs before restarting.
2. Try a normal stop and start of the affected service.
   Demonstrate [forced termination](https://docs.docker.com/reference/cli/docker/compose/kill/) as a fallback when an immediate stop is necessary.
   Explain that the default signal prevents the application from finishing work or cleaning up.
   Use a single application container for this exercise.
3. Repeat the request and check the saved record and database uptime.
   Compare this result with replacing the container in the next step.

Ask what changes if the same failure returns after every restart.
A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) does not apply a corrected Compose configuration.
Have students explain when to redeploy a corrected revision and why deleting database volumes would obscure the diagnosis.

## Example investigation

A synthetic submission survives a database container restart but disappears after replacement.
Why did the restart give us false confidence?

1. [Inspect the running container](../operations/op/OP-015.md).
   The database writes to `/data`, but the only mount is `records:/backup`.
   The [named volume](../concepts/concept/CONCEPT-002.md) covers `/backup`, so the submission goes to the [container writable layer](../concepts/concept/CONCEPT-001.md).
2. Predict the result of each test before running it.
   [Restarting preserves the layer](../principles/prin/PRIN-001.md), so the submission remains.
   Replacing the container gives it a fresh layer.
   Compare container IDs and look up the submission after each test.
3. Apply the supplied patch that mounts `records:/data`.
   Write a fresh submission and replace the container again.
   Verify that the replacement [reuses the same storage](../principles/prin/PRIN-002.md) and can read the new submission.
   Correcting the mount cannot recover the discarded layer.

For a changed case, use a [bind mount](../concepts/concept/CONCEPT-003.md) at `/data`.
If the replacement points to a different, empty host directory, does a missing submission prove deletion?
Ask students to identify the original directory and explain what they would check there.
