---
key: replacement_reuses_mounted_data
status: proposed
---

# PRIN-002 · A replacement can reuse mounted data

A replacement container can read previously saved files if it mounts the same retained [named volume](../../concepts/concept/CONCEPT-002.md) or [host directory](../../concepts/concept/CONCEPT-003.md) and has permission to read them.

With the same source mounted at the database's data directory, expect the saved vote to remain visible.
Switch to an empty volume at that destination and the vote will be absent even if the original volume still holds it.

In the [storage investigation](../../topics/containers.md#worked-example), [inspect the mounts](../../operations/op/OP-015.md) and compare both source and destination across replacements.
