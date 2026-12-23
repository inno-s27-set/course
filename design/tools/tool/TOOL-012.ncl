{
  key = "docker_compose",
  kind = "CLI",
  status = "proposed",
  title = "Docker Compose",
  group = "lab",
  order = 14,
  setup = "Staff supply the Compose file, project directory and service names.",
  example = m%"
    [OP-009 · Deploy a revision to staging](../../operations/op/OP-009.md) · [OP-015 · Inspect a running container](../../operations/op/OP-015.md)

    Run `docker compose ps` on staging. Match the database service to its container before inspecting its storage.
  "%,
}
