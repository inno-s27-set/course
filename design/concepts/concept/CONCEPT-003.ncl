{
  key = "bind_mount",
  title = "Bind mount",
  status = "proposed",
  definition = m%"
    A bind mount makes a specific host file or directory accessible at a path inside a container.
  "%,
  example = m%"
    In the [storage investigation](../../topics/containers.md#worked-example), compare `./records:/data` with `records:/data` in Compose.
    The first uses a host directory and the second uses a [named volume](CONCEPT-002.md).
    Both expose the same destination, so inspect the mount type and source to tell them apart.
  "%,
}
