fun r => {
  title = "Where containers store data",
  members = [r.concepts.networking.published_port],
  sections = [
    {
      key = "container_writable_layer", kind = "concept", course_term = true,
      title = "Container writable layer",
      definition = m%"
        The writable layer stores changes a container makes to its own filesystem outside mounted paths.
        Each container has its own layer, even when two containers use the same image.
      "%,
      examples = [{body = "Mount a volume at `/backup` and write a file to an unmounted `/data` directory. Removing the container deletes that file even if you keep the volume."}],
      related = [r.concepts.containers.storage.named_volume],
    },
    {
      key = "named_volume", kind = "concept", course_term = true,
      title = "Named volume",
      definition = m%"
        A named volume is storage Docker manages under a name on a Docker host.
        The volume name identifies the storage and the mount destination identifies where the container sees it.
      "%,
      examples = [{body = "In Compose, `records:/data` mounts the volume named `records` at `/data`."}],
    },
    {
      key = "bind_mount", kind = "concept", course_term = true,
      title = "Bind mount",
      definition = "A bind mount makes a specific host file or directory accessible at a path inside a container.",
      examples = [{body = "In Compose, `./records:/data` mounts a host directory. Compare the source with `records:/data`. Both use the same destination."}],
      related = [r.concepts.containers.storage.named_volume],
    },
    {
      key = "restart_preserves_writable_layer", kind = "principle", course_term = true,
      title = "A container keeps its writable layer across restarts",
      definition = "Stopping and starting the same container preserves its writable layer. Removing the container discards that layer.",
      examples = [{body = "Write a file outside any mount. If the application leaves it alone, the file survives a restart. A new container from the same image has its own layer and lacks that file. Compare container IDs to check whether a replacement occurred."}],
      related = [r.concepts.containers.storage.container_writable_layer],
    },
    {
      key = "replacement_reuses_mounted_data", kind = "principle", course_term = true,
      title = "A replacement can reuse mounted data",
      definition = "A replacement container can read previously saved files if it mounts the same retained named volume or host directory and has permission to read them.",
      examples = [{body = "Save a vote in a database that stores its files in a volume at `/data`. Compare the mount source and destination before and after replacement. Reuse the same volume at `/data` and the vote remains visible. Mount an empty volume there and the original volume still holds the vote, but the database can no longer see it."}],
      related = [r.concepts.containers.storage.named_volume, r.concepts.containers.storage.bind_mount],
    },
  ],
}
