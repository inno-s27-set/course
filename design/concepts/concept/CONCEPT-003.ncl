{
  term = (import "../../../wiki/registry.ncl").concepts.containers.storage.bind_mount,
  status = "proposed",
  example = m%"
    In the [storage investigation](../../topics/containers.md#worked-example), compare `./records:/data` with `records:/data` in Compose.
    The first uses a host directory and the second uses a [named volume](CONCEPT-002.md).
    Both expose the same destination, so inspect the mount type and source to tell them apart.
  "%,
}
