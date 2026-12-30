let c = import "../../contracts.ncl" in
let r = import "../../registry.ncl" in
let step = {
  action = "Locate the request in the event log.",
  result = "The event has the same path and request ID.",
  knowledge = [
    { item = r.concepts.published-port, actions = ["recognize", "explain"] },
    { item = r.principles.loopback-only-publication, actions = ["apply"] },
  ],
  assesses = { concepts = [r.concepts.published-port], principles = [r.principles.loopback-only-publication], levels = [r.competencies.trace-behavior.indicators.match-events.levels.basic] },
  requires = { concepts = [r.concepts.loopback-address] },
  tools.environment = [r.tools.curl],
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
  operations-order = ["send", "match"],
  operations = {
    send = { requires = {}, assesses = { concepts = [r.concepts.published-port] }, action = "Request the page.", result = "The server returns the page." },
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
      checkpoint = {
        scope = "LAB-04//EX-03",
        checks-order = ["route", "event"],
        checks = {
          route = question,
          event = std.record.update "prompt" "Repeat the probe and identify the new event." question,
        },
      },
    } | (import "../../labs/draft.ncl"),
  quiz =
    let sample = {
      week = 3,
      competency = r.competencies.trace-behavior.id,
      level = "Apply",
      sampling = { guidance = "unknown", scope = "Match events", support = "Provide a trace.", performance = "apply" },
      prompt = "Which recorded request and event belong together?",
      expected = "The selected pair shares a request identifier and path.",
      operations-order = ["read", "match"],
      operations = {
        read = {
          action = "Read the endpoint in the supplied request.",
          result = "The client uses the published port.",
          requires = {},
          assesses = { concepts = [r.concepts.published-port] },
        },
        "match" = std.record.remove "tools" step,
      },
    }
    in
    {
      id = "QUIZ-04",
      checks-order = ["probe", "paper"],
      checks = {
        probe = sample & { software-need = "Record a request ID." },
        paper = sample & { no-software = "Use a printed trace." },
      },
    } | (import "../../assessment/quiz.ncl"),
  activity =
    {
      id = "probe",
      minutes = 5,
      task = "Match the request.",
      support = "Supply the event view.",
      operations-order = ["match"],
      operations."match" = (std.record.remove "assesses" step) & { practises = step.assesses, role = "guided" },
    } | c.activity,
}
