let r = import "../../../../../../registry.ncl" in
let Exercise = import "../../../../../../labs/exercise.ncl" in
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
  activities-order = ["orient", "trace"],
  activities = {
    orient = {
      operations-order = ["read-starting-poll"],
      operations = {
        read-starting-poll = {
          support = "Display the starting page.",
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
    },
    trace = {
      operations-order = ["annotate-events"],
      operations = {
        annotate-events = {
          support = "Model the first change.",
          action = "Annotate the printed events.",
          result = "The trace shows the order of changes.",
          role = "guided",
          requires = {},
          practises = { concepts = [r.concepts.current-state-and-event-history] },
          tools.supporting = [],
        },
      },
      minutes = 40,
      task = "Annotate each event.",
    }
  },
} | Exercise
