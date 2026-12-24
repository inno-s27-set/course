---
key: replacement_reuses_mounted_data
status: proposed
---

# PRIN-002 · A replacement can reuse mounted data

A replacement container can read previously saved files if it mounts the same retained [named volume](../../../wiki/containers/storage.md#named_volume) or [host directory](../../../wiki/containers/storage.md#bind_mount) and has permission to read them.

With the same source mounted at the database's data directory, expect the saved vote to remain visible.
Switch to an empty volume at that destination and the vote will be absent even if the original volume still holds it.

In the [storage investigation](../../topics/containers.md#worked-example), inspect the mounts and compare both source and destination across replacements.
