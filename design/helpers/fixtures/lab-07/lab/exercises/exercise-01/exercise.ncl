let r = import "../../../../../../registry.ncl" in
let Exercise = import "../../../../../../labs/exercise.ncl" in
let state = r.concepts.current-state-and-event-history.id in
{
  minutes = 45,
  checkpoint = {
    checks-order = ["observe"],
    checks.observe = {
      prompt = "How did each change affect the final count?",
      kind = 'Demonstration,
      guidance = "guided",
      operations-order = ["compare"],
      operations.compare = { requires = {}, assesses = { concepts = [r.concepts.current-state-and-event-history] }, action = "Compare the choices with the events.", result = "Each voter has one final choice." },
      expected = "Match each final choice to its event.",
      ta-instructions = "Use the supplied example.",
    },
  },
  student = {
    title = "Trace a changed choice",
    sections = [
      {
        heading = "Trace",
        text = m%"
          Print the [event list](events.csv) or run `cat events.csv` from this directory.
          Mark each change on the list.
          Give the final counts.
        "%,
      },
    ],
  },
  requires = [],
  activities-order = ["orient", "trace"],
  activities = {
    orient = {
      operations-order = ["read-starting-poll"],
      operations = {
        read-starting-poll = {
          action = "Read the starting poll aloud.",
          result = "The group identifies the seeded poll.",
          role = "guided",
          requires = {},
          practises = {},
          tools.supporting = [],
        },
      },
      minutes = 5,
      task = "Read the seeded poll aloud.",
      support = "Display the starting page.",
    },
    trace = {
      operations-order = ["annotate-events"],
      operations = {
        annotate-events = {
          action = "Annotate the printed events.",
          result = "The trace shows the order of changes.",
          role = "guided",
          requires = {},
          practises = {},
          tools.supporting = [],
        },
      },
      minutes = 40,
      task = "Annotate each event.",
      support = "Model the first change.",
      teaching = { "%{state}" = "guided" },
    }
  },
  capabilities = { trace = "Provide an ordered list of vote events." },
  instructor = { evidence = ["Check that the student crosses out the superseded choice."] },
} | Exercise
