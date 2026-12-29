let r = import "../../registry.ncl" in
let c = import "../../contracts.ncl" in
let rows = r.competencies.inspect-stored-state.indicators.compare-rows.levels in
{
  id = "compare-votes",
  actor = "student",
  minutes = 15,
  task = "Explain what changed when Ana switched her vote.",
  support = "Supply the query for poll 17 and the two candidate rows.",
  operations-order = ["identify-vote", "follow-query", "check-other-poll"],
  operations = {
    identify-vote = {
      action = "Follow the example matching Ana to one of the two rows by poll and voter.",
      result = "The selected key identifies Ana in poll 17.",
      role = "introduce",
      requires = {},
      introduces = { levels = [r.competencies.inspect-stored-state.indicators.select-record.levels.basic], concepts = [r.concepts.composite-key] },
    },
    follow-query = {
      action = "Run the supplied query before and after the switch and explain the change.",
      result = "Ana’s choice changes from A to B for the same key.",
      role = "guided",
      tools.environment = [r.tools.psql],
      requires = {},
      practises = {
        principles = [
          r.principles.latest-accepted-update
        ],
        levels = [
          rows.basic
        ]
      },
      knowledge = [{ item = r.principles.latest-accepted-update, actions = ["apply"] }],
    },
    check-other-poll = {
      action = "Adapt the filter for poll 18 without hints and justify why its rows rule out a second update.",
      result = "The comparison isolates poll 18 and shows no change.",
      role = "independent",
      tools.environment = [r.tools.psql],
      practises = {},
      requires = { levels = [rows.intermediate], concepts = [r.concepts.composite-key] },
    },
  },
} | c.activity
