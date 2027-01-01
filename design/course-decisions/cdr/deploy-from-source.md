<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/deploy-from-source.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:deploy-from-source · Deploy to staging from source over SSH

Accepted for SET staging labs.

## Context

Students need to connect a tested revision to the behavior they observe on [their staging VM](../../constraints/con/staging-vm-resources.md).
[Network access](../../constraints/con/deployment-access.md) rules out relying on direct deployment from hosted CI.

## Decision

Use GitHub Actions for builds and tests.
Students connect over SSH, update the checkout from [their practice fork](use-practice-forks.md) and run Docker Compose on the VM.
They verify the deployed revision and troubleshoot failures.

The [lab plan](../../delivery/verify-release.md#early-staging-exercises-proposal) introduces a supplied command before students perform the steps manually.
Measure build time and test [retry behavior](../../delivery/lab-lifecycle.md#repeatable-staging-deployment-proposal) within the [lab budget](../../constraints/con/investigation-time.md).

## Environment checks

Build from the [pinned inputs](pin-lab-dependencies.md) and run the application and checker together within the [VM budget](../../constraints/con/staging-vm-resources.md).
Check [application access](use-http-on-staging.md) and rehearse [switching labs on the same VM](discard-staging-state.md).

## Alternatives and consequences

| Approach                       | Network dependency                                  | Cost or benefit                                                                           |
| ------------------------------ | --------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Pull source on the VM          | VM needs access to the repository and build inputs. | Students can inspect each step. A rebuild takes time and can differ from CI.              |
| Pull a prebuilt image          | VM needs registry access.                           | A pinned image can reuse the tested artifact. Publishing and accessing images adds setup. |
| Deploy directly from hosted CI | Runner needs a reliable route to the VM.            | Reduces manual steps but makes deployment depend on connectivity we cannot guarantee.     |

Pulling an image remains feasible.
For SET, source deployment makes the checkout and build visible to students.

## S27 review

[Checking the deployed revision](verify-deployed-work.md) helps students connect a change to observed behavior for [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).
It can expose a stale checkout in [RISK:staging-build-failure](../../risks/risk/staging-build-failure.md), though rebuilding still costs time.

## Revisit when

Reconsider image delivery if rebuilding regularly exceeds the lab budget or the course needs to demonstrate promotion of an identical tested artifact.
