---
key: container_writable_layer
status: proposed
---

# CONCEPT-001 · Container writable layer

<!-- Generated from CONCEPT-001.ncl by render_concept_records.py -->

The writable layer stores changes a container makes to its own filesystem outside mounted paths.
Each container has its own layer, even when two containers use the same image.

[Student reference](../../../wiki/containers/storage.md#container_writable_layer)

> **Example.**
> In the [storage investigation](../../topics/containers.md#worked-example), the database writes to `/data`.
> If the only [volume](CONCEPT-002.md) is mounted at `/backup`, writes to `/data` go to the writable layer.
> The presence of a volume alone tells us little about a particular file.
