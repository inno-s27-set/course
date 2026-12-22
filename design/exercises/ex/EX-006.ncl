{
  title = "Explain both counts from stored choices",
  description = m%"
    Trace a switch by one voter who also voted in another poll.
    Use poll and voter IDs to explain the refreshed counts and distinguish the write from the read.
    Students should already be able to navigate source and inspect a browser request.
    Change the voter to test whether students can adapt their filters.

    Use the [pinned lab](../../../labs/README.md#instructor-checkout) for instructions, checks and reset.
    The [investigation budget](../../constraints/con/CON-007.md) includes help and evidence collection.
  "%,
  lab = "lab-07",
  implementation = "implemented",
  directory = "lab/exercises/exercise-01",
  capabilities = {
    write = "A voter can replace A with B in an open poll without changing another voter or poll. Refresh shows the saved choice.",
    rows = "A separate SQL session can inspect poll, voter and choice before and after the switch, join by account ID and distinguish an empty result from a query failure.",
    trace = "The vote response and a local server event share a request ID. Source identifies the handler and write.",
    display = "After owner closure, the voter can compare both counts in a fresh results response and the rendered page.",
  },
  outcomes = [
    {
      id = "W7-01",
      items = ["OP-001", "OP-004", "OP-006", "OP-007"],
      targets = ["CMP-002", "CMP-012", "CMP-015", "CMP-019"],
      rationale = "A supplied lookup may reveal the filter. Save the attempt before offering the join or navigation hint.",
      level = "Apply",
      requires = [],
      action = "Match the changed vote to a request, event and stored choice. Reconcile the refreshed page with both counts.",
      criterion = "Show Ana moving from A to B in 17 while Ben and poll 18 stay unchanged. Justify 1/1 from the selected rows.",
      limit = "Adapt supplied SQL. No join authoring or repair is required.",
    },
  ],
  activities = [
    {
      id = "inspect",
      minutes = 10,
      outcomes = ["W7-01"],
      requires = [],
      task = "Predict the counts, capture the switch and try to isolate the affected choice.",
      support = "Attempt individually. Record progress at ten minutes or the first hint.",
      supplied = ["Lookup for a different voter and the working application"],
      decisions = ["Which filters identify the same choice across the switch?"],
      results = ["Record the prediction, filters, elapsed time and last unaided step, including any unfinished work."],
      teaching = {
        OP-001 = "independent",
        OP-006 = "assume",
        OP-007 = "assume",
      },
    },
    {
      id = "join",
      minutes = 20,
      outcomes = ["W7-01"],
      requires = ["inspect"],
      task = "Complete the lookup and explain which accounts and rows contribute. Match the request to the event and locate the write.",
      support = "Offer missing steps after recording the first attempt.",
      supplied = ["Account join and trace hints"],
      decisions = ["Which IDs connect these observations? Which row is a control?"],
      results = ["Show Ana A then B in 17, Ben A and Ana A in 18 unchanged, and the event and handler for the switch."],
      teaching = {
        OP-001 = "guided",
        OP-004 = "guided",
        OP-007 = "guided",
      },
    },
    {
      id = "page",
      minutes = 15,
      outcomes = ["W7-01"],
      requires = ["join"],
      task = "Compare the refreshed counts with the results response and the earlier prediction.",
      support = "Check the active account and closure state before interpreting the display.",
      supplied = ["Owner and voter roles"],
      decisions = ["Which request supplied this page? Why does the other poll contribute nothing?"],
      results = ["Match the fresh 1/1 result to the selected choices. Record any discrepancy before continuing."],
      teaching = {
        OP-006 = "guided",
      },
    },
  ],
}
