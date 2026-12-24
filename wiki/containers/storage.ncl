fun r => {
  title = "Where containers store data",
  sections = [
    {
      key = "container_writable_layer", kind = "concept", course_id = "CONCEPT-001",
      title = "Container writable layer",
      definition = m%"
        The writable layer stores changes a container makes to its own filesystem outside mounted paths.
        Each container has its own layer, even when two containers use the same image.
      "%,
      example = "Mount a volume at `/backup` and write a file to an unmounted `/data` directory. Removing the container deletes that file even if you keep the volume.",
      related = [r.concepts.containers.storage.named_volume],
    },
    {
      key = "named_volume", kind = "concept", course_id = "CONCEPT-002",
      title = "Named volume",
      definition = m%"
        A named volume is storage Docker manages under a name on a Docker host.
        The volume name identifies the storage and the mount destination identifies where the container sees it.
      "%,
      example = "In Compose, `records:/data` mounts the volume named `records` at `/data`.",
    },
    {
      key = "bind_mount", kind = "concept", course_id = "CONCEPT-003",
      title = "Bind mount",
      definition = "A bind mount makes a specific host file or directory accessible at a path inside a container.",
      example = "In Compose, `./records:/data` mounts a host directory. Compare the source with `records:/data`. Both use the same destination.",
      related = [r.concepts.containers.storage.named_volume],
    },
    {
      key = "replacement_reuses_mounted_data", kind = "principle",
      title = "A replacement can reuse mounted data",
      definition = "A replacement container can read previously saved files if it mounts the same retained named volume or host directory and has permission to read them.",
      example = "Mount an empty volume at the same path and the files disappear from view even if the original volume still holds them.",
      related = [r.concepts.containers.storage.named_volume, r.concepts.containers.storage.bind_mount],
    },
  ],
}
