{
  term = (import "../../../wiki/registry.ncl").concepts.containers.storage.named_volume,
  status = "proposed",
  example = m%"
    In the [storage investigation](../../topics/containers.md#worked-example), `records:/data` mounts the volume named `records` at `/data`.
    Another volume named `scratch` can appear at the same destination in a replacement container.
    The path alone cannot identify the volume.
  "%,
}
