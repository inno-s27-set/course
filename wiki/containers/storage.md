# Where containers store data

<a id="container_writable_layer"></a>

## Container writable layer

The writable layer stores changes a container makes to its own filesystem outside mounted paths.
Each container has its own layer, even when two containers use the same image.

> **Example.** Mount a volume at `/backup` and write a file to an unmounted `/data` directory. Removing the container deletes that file even if you keep the volume.

See also · [Named volume](storage.md#named_volume)

<a id="named_volume"></a>

## Named volume

A named volume is storage Docker manages under a name on a Docker host.
The volume name identifies the storage and the mount destination identifies where the container sees it.

> **Example.** In Compose, `records:/data` mounts the volume named `records` at `/data`.

Worked examples · [Data loss after redeployment](../examples/data_loss_after_redeployment.md)

<a id="bind_mount"></a>

## Bind mount

A bind mount makes a specific host file or directory accessible at a path inside a container.

> **Example.** In Compose, `./records:/data` mounts a host directory. Compare the source with `records:/data`. Both use the same destination.

See also · [Named volume](storage.md#named_volume)

<a id="restart_preserves_writable_layer"></a>

## A container keeps its writable layer across restarts

Stopping and starting the same container preserves its writable layer. Removing the container discards that layer.

> **Example.** Write a file outside any mount. If the application leaves it alone, the file survives a restart. A new container from the same image has its own layer and lacks that file. Compare container IDs to check whether a replacement occurred.

See also · [Container writable layer](storage.md#container_writable_layer)

Worked examples · [Data loss after redeployment](../examples/data_loss_after_redeployment.md)

<a id="replacement_reuses_mounted_data"></a>

## A replacement can reuse mounted data

A replacement container can read previously saved files if it mounts the same retained named volume or host directory and has permission to read them.

> **Example.** Save a vote in a database that stores its files in a volume at `/data`. Compare the mount source and destination before and after replacement. Reuse the same volume at `/data` and the vote remains visible. Mount an empty volume there and the original volume still holds the vote, but the database can no longer see it.

See also · [Named volume](storage.md#named_volume) · [Bind mount](storage.md#bind_mount)

Worked examples · [Data loss after redeployment](../examples/data_loss_after_redeployment.md)

Shared terms · [Published port](../networking.md#published_port)

## Worked examples

- [Data loss after redeployment](../examples/data_loss_after_redeployment.md)

[All concepts](../README.md#concepts)
