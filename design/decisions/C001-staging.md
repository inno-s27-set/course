# C001 — Deploy to staging from source over SSH

Accepted for SET staging labs.

## Context

Each student has a NixOS VM inside the university network.
GitHub-hosted runners cannot reliably reach these VMs.
Students need a way to connect a tested revision to the behavior they observe on staging.

## Decision

Use GitHub Actions for builds and tests.
Students connect over SSH, update the staging checkout from their fork and use Docker Compose to build and start the services.
See the [integration investigation](../integration.md).

## Alternatives and consequences

| Approach | Network dependency | Cost or benefit |
| --- | --- | --- |
| Pull source on the VM | VM needs access to the repository and build inputs. | Students can inspect each step. A rebuild takes time and can differ from CI. |
| Pull a prebuilt image | VM needs registry access. | A pinned image can reuse the tested artifact. Publishing and accessing images adds setup. |
| Deploy directly from hosted CI | Runner needs a reliable route to the VM. | Reduces manual steps but makes deployment depend on connectivity we cannot guarantee. |

The connectivity constraint rules out relying on direct deployment from hosted CI.
Pulling an image remains feasible.
For SET, source deployment makes the checkout and build visible to students.

## Revisit when

Reconsider image delivery if rebuilding regularly exceeds the lab budget or the course needs to demonstrate promotion of an identical tested artifact.
