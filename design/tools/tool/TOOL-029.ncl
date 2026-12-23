{
  key = "jq",
  kind = "CLI",
  status = "proposed",
  title = "jq",
  group = "candidate",
  order = 6,
  setup = "If selected, staff supply jq and a sample JSON response with a known field.",
  example = m%"
    [OP-012 · Send an HTTP request](../../operations/op/OP-012.md)

    Save the status response as `status.json` and run `jq '.status' status.json`. Compare the value with the original body.
  "%,
}
