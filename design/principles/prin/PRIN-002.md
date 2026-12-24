# [A replacement can reuse mounted data](../../../wiki/containers/storage.md#replacement_reuses_mounted_data)

With the same source mounted at the database's data directory, expect the saved vote to remain visible.
Switch to an empty volume at that destination and the vote will be absent even if the original volume still holds it.

In the [storage investigation](../../topics/containers.md#worked-example), inspect the mounts and compare both source and destination across replacements.
