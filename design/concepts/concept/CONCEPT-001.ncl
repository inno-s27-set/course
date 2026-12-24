{
  term = (import "../../../wiki/registry.ncl").concepts.containers.storage.container_writable_layer,
  status = "proposed",
  example = m%"
    In the [storage investigation](../../topics/containers.md#worked-example), the database writes to `/data`.
    If the only [volume](CONCEPT-002.md) is mounted at `/backup`, writes to `/data` go to the writable layer.
    The presence of a volume alone tells us little about a particular file.
  "%,
}
