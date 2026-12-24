---
key: bind_mount
status: proposed
---

# CONCEPT-003 · Bind mount

<!-- Generated from CONCEPT-003.ncl by render_concept_records.py -->

A bind mount makes a specific host file or directory accessible at a path inside a container.

[Student reference](../../../wiki/containers/storage.md#bind_mount)

> **Example.**
> In the [storage investigation](../../topics/containers.md#worked-example), compare `./records:/data` with `records:/data` in Compose.
> The first uses a host directory and the second uses a [named volume](CONCEPT-002.md).
> Both expose the same destination, so inspect the mount type and source to tell them apart.
