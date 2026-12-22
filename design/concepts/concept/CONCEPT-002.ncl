{
  key = "named_volume",
  title = "Named volume",
  status = "proposed",
  definition = m%"
    A named volume is storage Docker manages under a name on a Docker host.
    The volume name identifies the storage and the mount destination identifies where the container sees it.
  "%,
  example = m%"
    In the [storage investigation](../../topics/containers.md#worked-example), `records:/data` mounts the volume named `records` at `/data`.
    Another volume named `scratch` can appear at the same destination in a replacement container.
    The path alone cannot identify the volume.
  "%,
}
