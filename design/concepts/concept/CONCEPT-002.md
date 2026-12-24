---
key: named_volume
status: proposed
---

# CONCEPT-002 · Named volume

<!-- Generated from CONCEPT-002.ncl by render_concept_records.py -->

A named volume is storage Docker manages under a name on a Docker host.
The volume name identifies the storage and the mount destination identifies where the container sees it.

[Student reference](../../../wiki/containers/storage.md#named_volume)

> **Example.**
> In the [storage investigation](../../topics/containers.md#worked-example), `records:/data` mounts the volume named `records` at `/data`.
> Another volume named `scratch` can appear at the same destination in a replacement container.
> The path alone cannot identify the volume.
