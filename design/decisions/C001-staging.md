# C001 — Deploy to staging from source over SSH

Accepted for SET staging labs.

## Context

Students need to connect a tested revision to the behavior they observe on [their staging VM](../constraints.md#con-011).
[Network access](../constraints.md#con-012) rules out relying on direct deployment from hosted CI.

## Decision

Use GitHub Actions for builds and tests.
Students connect over SSH, update the checkout from [their practice fork](../constraints.md#con-015) and run Docker Compose on the VM.
They verify the deployed revision and troubleshoot failures.

The [earlier lab plan](../topics/integration.md#early-staging-exercises-proposal) introduces a supplied command before students perform the steps manually.
Pilot the build time and [retry behavior](../delivery/lab-lifecycle.md#repeatable-staging-deployment-proposal) within the [lab budget](../constraints.md#con-007).

## Alternatives and consequences

| Approach | Network dependency | Cost or benefit |
| --- | --- | --- |
| Pull source on the VM | VM needs access to the repository and build inputs. | Students can inspect each step. A rebuild takes time and can differ from CI. |
| Pull a prebuilt image | VM needs registry access. | A pinned image can reuse the tested artifact. Publishing and accessing images adds setup. |
| Deploy directly from hosted CI | Runner needs a reliable route to the VM. | Reduces manual steps but makes deployment depend on connectivity we cannot guarantee. |

Pulling an image remains feasible.
For SET, source deployment makes the checkout and build visible to students.

## Revisit when

Reconsider image delivery if rebuilding regularly exceeds the lab budget or the course needs to demonstrate promotion of an identical tested artifact.
