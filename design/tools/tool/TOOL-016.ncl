{
  key = "curl",
  kind = "CLI",
  status = "proposed",
  title = "curl",
  group = "lab",
  order = 16,
  setup = m%"
    Staff supply an HTTP URL reachable from the test host and a harmless status endpoint.
  "%,
  example = m%"
    [OP-012 · Send an HTTP request](../../operations/op/OP-012.md)

    Run `curl -i <url>` with the supplied URL. Compare the HTTP status and body with the response from the other host.
  "%,
}
