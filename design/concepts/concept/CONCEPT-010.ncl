{
  key = "current_state_and_event_history",
  title = "Current state and event history",
  status = "proposed",
  definition = m%"
    Current state describes what holds now. An event history records changes over time.
    Several events can contribute to one current value, and different histories can end in the same state.
  "%,
  context = "Lecture Polls",
  example = m%"
    In the [vote investigation](../../topics/database.md#worked-example), a current B could follow an A or be the voter’s first choice.
    To tell which happened, inspect the accepted events.
  "%,
}
