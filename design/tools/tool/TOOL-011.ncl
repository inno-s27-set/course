{
  key = "docker",
  kind = "platform",
  status = "proposed",
  title = "Docker",
  group = "lab",
  order = 13,
  setup = "Staff provide installation checks and identify the database data directory.",
  example = m%"
    [OP-015 · Inspect a running container](../../operations/op/OP-015.md)

    Run `docker inspect <container>` for the selected database container. Compare the mount destination with the data directory.
  "%,
}
