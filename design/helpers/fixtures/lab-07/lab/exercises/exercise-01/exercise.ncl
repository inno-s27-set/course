let r = import "../../../../../../registry.ncl" in
let Exercise = import "../../../../../../labs/exercise.ncl" in
let state = r.concepts.current_state_and_event_history in
{
  id = "EX-01",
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
  outcomes = [{
    id = "baseline",
    level = "Understand",
    requires = [],
    targets = [r.competencies.trace_behavior],
    action = "Describe the initial poll.",
    criterion = "Name the two voters and their choices.",
    limit = "The page alone cannot establish how votes are stored.",
    rationale = "The pair needs a common starting state.",
  }, {
    id = "counts",
    level = "Apply",
    requires = [],
    items = [state],
    targets = [r.competencies.trace_behavior],
    action = "Trace the choices by voter.",
    criterion = "Count each voter once.",
    limit = "The trace covers one poll.",
    rationale = "A changed choice separates history from current state.",
  }],
  activities = [{
    id = "orient",
    operations = [
      {
        action = "Read the starting poll aloud.",
        result = "The group identifies the seeded poll.",
        role = "guided",
        tools = [],
      },
    ],
    minutes = 5,
    task = "Read the seeded poll aloud.",
    support = "Display the starting page.",
    outcomes = ["baseline"],
  }, {
    id = "trace",
    operations = [
      {
        action = "Annotate the printed events.",
        result = "The trace shows the order of changes.",
        role = "guided",
        tools = [],
      },
    ],
    minutes = 40,
    outcomes = ["counts"],
    task = "Annotate each event.",
    support = "Model the first change.",
    teaching = { "%{state}" = "guided" },
  }],
  capabilities = { trace = "Provide an ordered list of vote events." },
  instructor = { evidence = ["Check that the student crosses out the superseded choice."] },
} | Exercise
