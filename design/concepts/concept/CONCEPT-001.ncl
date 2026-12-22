{
  key = "container_writable_layer",
  title = "Container writable layer",
  status = "proposed",
  definition = m%"
    The writable layer stores changes a container makes to its own filesystem outside mounted paths.
    Each container has its own layer, even when two containers use the same image.
  "%,
  example = m%"
    In the [storage investigation](../../topics/containers.md#worked-example), the database writes to `/data`.
    If the only [volume](CONCEPT-002.md) is mounted at `/backup`, writes to `/data` go to the writable layer.
    The presence of a volume alone tells us little about a particular file.
  "%,
}
