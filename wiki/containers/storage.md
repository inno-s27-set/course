# Where containers store data

<a id="container_writable_layer"></a>

## Container writable layer

The writable layer stores changes a container makes to its own filesystem outside mounted paths.
Each container has its own layer, even when two containers use the same image.

Mount a volume at `/backup` and write a file to an unmounted `/data` directory. Removing the container deletes that file even if you keep the volume.

See also · [Named volume](storage.md#named_volume)

<a id="named_volume"></a>

## Named volume

A named volume is storage Docker manages under a name on a Docker host.
The volume name identifies the storage and the mount destination identifies where the container sees it.

In Compose, `records:/data` mounts the volume named `records` at `/data`.

<a id="bind_mount"></a>

## Bind mount

A bind mount makes a specific host file or directory accessible at a path inside a container.

In Compose, `./records:/data` mounts a host directory. Compare the source with `records:/data`. Both use the same destination.

See also · [Named volume](storage.md#named_volume)

<a id="replacement_reuses_mounted_data"></a>

## A replacement can reuse mounted data

A replacement container can read previously saved files if it mounts the same retained named volume or host directory and has permission to read them.

Mount an empty volume at the same path and the files disappear from view even if the original volume still holds them.

See also · [Named volume](storage.md#named_volume) · [Bind mount](storage.md#bind_mount)

[All concepts](../README.md#concepts)
