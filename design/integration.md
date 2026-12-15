# Continuous integration and staging deployment

GitHub Actions builds and tests the change.
Students connect to their NixOS staging VM over SSH, pull the source from their own fork and run Docker Compose there.
The university network may require a VPN, and connectivity from hosted runners is unreliable.
Keep the integration workflow independent of VM reachability.
Students perform the release step and must check which revision reached staging.

## Lecture

Draw the path from the student's branch to a pull request, a workflow run, a merge and a staging checkout.
Distinguish continuous integration, continuous delivery and continuous deployment by what the pipeline verifies, prepares and releases.
Compare manual deployment from source with pulling a prebuilt image and deploying from CI.
Use network reachability, build repeatability and manual effort as criteria.
The course supplies workflow files and patches.
Students read and troubleshoot the configuration.

## Proposed practice and checks

| Outcome | Bloom level | Lab practice | Individual evidence |
| --- | --- | --- | --- |
| Explain workflow structure and triggers | Understand | Map a YAML excerpt to the event, runner, jobs and steps in a run. | Given a branch filter and two events, predict which starts a run. |
| Trace job dependencies and failures | Analyze | Locate the first failed step and identify skipped jobs. | Interpret a changed log and distinguish failure from a job that never ran. |
| Explain environment variables and secrets | Understand | Compare a local configuration with names available to CI without displaying secret values. | Identify which missing setting explains a supplied diagnostic and how to check its presence safely. |
| Run builds and tests and retrieve artifacts | Apply | Trigger a supplied workflow with inputs and inspect its test report. | Show the run, selected input, revision and matching report. |
| Explain cache behavior | Understand | Compare a cache hit and miss in supplied logs. | Predict the effect of a cache key that omits a changed dependency lockfile. |
| Require CI checks on a protected branch | Apply | Add a known check to the fork's rules and inspect a blocked PR. | Show that a peer approval alone cannot satisfy a failing required check. |
| Deploy and verify a revision | Apply | Pull the selected revision on staging, build and start services with the supplied Compose instructions and run a smoke check. | Compare the expected revision with the running application's version and demonstrate the expected behavior. |

## Proposed investigation — CI passes but staging still shows the bug

Prepare a staging instance running an earlier version.
Give students a passing workflow for a newer revision and the intended staging behavior.
Ask which evidence distinguishes a regression from a stale deployment.

1. Check the workflow's revision and the intended deployment revision.
   A PR test run can refer to a different commit from the merged branch.
2. Compare the VM checkout and running service with the intended revision.
   Updating a checkout alone does not replace a running container.
3. Follow the supplied deployment procedure and repeat the version and behavior checks.

Proposed prerequisite for this exercise — expose the build revision through a version endpoint or image metadata populated at build time.
Until that exists, limit assessment claims to the checkout and observed service behavior.
Pilot the workflow in a student fork, including required check names, triggers and manual dispatch.
