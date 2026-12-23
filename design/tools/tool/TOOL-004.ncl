{
  key = "openobserve",
  kind = "platform",
  status = "proposed",
  title = "OpenObserve",
  group = "lab",
  order = 9,
  setup = m%"
    Staff provide access to a log stream with request IDs and a matching browser capture.
  "%,
  example = m%"
    [OP-004 · Find a request in the logs](../../operations/op/OP-004.md)

    Select the stream and time range, filter by the request ID from the capture and open the matching event.
    If nothing matches, check the time range and stream before concluding that the request never arrived.
  "%,
}
