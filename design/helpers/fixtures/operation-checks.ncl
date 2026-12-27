let c = import "../../contracts.ncl" in
let r = import "../../registry.ncl" in
let step = {
  action = "Locate the request in the event log.",
  result = "The event has the same path and request ID.",
  knowledge = [
    { item = r.concepts.published-port, actions = ["recognize", "explain"] },
    { item = r.principles.loopback-only-publication, actions = ["apply"] },
  ],
  competencies = [r.competencies.trace-behavior.indicators.match-events.levels.basic],
  requires = [r.concepts.loopback-address],
  tools = [r.tools.curl],
}
in
let question = {
  kind = 'Demonstration,
  prompt = m%"
    Send a request from your laptop.
    Show which event it produced.
  "%,
  expected = "Establish that the laptop reached the server and identify the matching event.",
  guidance = "unknown",
  ta-instructions = "Prepare the event view.",
  hint = "Compare request IDs.",
  limitations = "A tunnel cannot establish direct access.",
  operation-order = ["send", "match"],
  operation = {
    send = { action = "Request the page.", result = "The server returns the page." },
    "match" = step,
  },
}
in
{
  exercise =
    {
      draft = true,
      minutes = 10,
      student = { title = "Trace a request", sections = [{ heading = "Probe", text = "Send a request." }] },
      capabilities.request-log = "Record a request ID.",
      checkpoint = {
        scope = "LAB-04//EX-03",
        check-order = ["route", "event"],
        check-by-id = {
          route = question,
          event = std.record.update "prompt" "Repeat the probe and identify the new event." question,
        },
      },
    } | (import "../../labs/draft.ncl"),
  standalone = {
    check-by-id | not_exported | c.scoped-check-definitions "PLAN-04" = {
      probe = question & { software-need = "Record a request ID." },
      paper = (std.record.update "kind" 'WrittenResponse question) & { no-software = "Use a printed trace." },
    },
    checks | Array c.check = c.ordered ["probe", "paper"] check-by-id,
  },
  activity =
    {
      id = "probe",
      minutes = 5,
      task = "Match the request.",
      support = "Supply the event view.",
      operations = [step & { id = "match", role = "guided" }],
    } | c.activity,
}
