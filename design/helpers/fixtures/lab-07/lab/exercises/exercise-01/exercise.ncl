let r = import "../../../../../../registry.ncl" in
let Exercise = import "../../../../../../labs/exercise.ncl" in
let state = r.concepts.current-state-and-event-history.id in
{
  key = "EX-01",
  id = "EX@LAB-07//EX-01",
  minutes = 45,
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
  activities = [
    {
      id = "orient",
      operations = [
        {
          id = "read-starting-poll",
          action = "Read the starting poll aloud.",
          result = "The group identifies the seeded poll.",
          role = "guided",
          tools = [],
        },
      ],
      minutes = 5,
      task = "Read the seeded poll aloud.",
      support = "Display the starting page.",
      outcomes = [r.outcomes.plan-07.trace-vote],
    },
    {
      id = "trace",
      operations = [
        {
          id = "annotate-events",
          action = "Annotate the printed events.",
          result = "The trace shows the order of changes.",
          role = "guided",
          tools = [],
        },
      ],
      minutes = 40,
      outcomes = [r.outcomes.plan-07.explain-count],
      task = "Annotate each event.",
      support = "Model the first change.",
      teaching = { "%{state}" = "guided" },
    }
  ],
  capabilities = { trace = "Provide an ordered list of vote events." },
  instructor = { evidence = ["Check that the student crosses out the superseded choice."] },
} | Exercise
