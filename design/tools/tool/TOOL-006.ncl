{
  key = "browser",
  kind = "browser",
  status = "proposed",
  title = "Browser",
  group = "lab",
  order = 1,
  setup = m%"
    Staff provide the poll URL and separate teacher and student accounts.
    Use separate profiles so voting as Ana leaves the teacher session intact.
  "%,
  example = m%"
    [Check a page after a browser action](../../operations/op/OP-006.md) by reloading the results for closed poll 17 as Ana with the Network panel in [Browser DevTools](TOOL-023.md) open.
    Find the response for poll 17 and copy its request ID for the log search.
  "%,
}
