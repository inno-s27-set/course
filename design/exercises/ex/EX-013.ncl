{
  title = "Explain two wrong results",
  description = m%"
    Distinguish a selection error from an allocation error using a read-only replay.
    Students can already identify current choices by voter and poll.
    Ask which result would change if the unrelated choice were absent.

    Use the [pinned lab](../../../labs/README.md#instructor-checkout) for instructions, checks and reset.
    The [investigation budget](../../constraints/con/CON-007.md) includes help and evidence collection.
  "%,
  lab = "lab-07",
  implementation = "implemented",
  directory = "lab/exercises/exercise-02",
  capabilities = {
    snapshot = "Students can group current choices by poll and choice and compare the target rows with the full three-row snapshot.",
    replay = "From the same rows, show all choices credited to A first across polls and then within poll 17. Run the working tally on the filtered pair without mutating storage.",
  },
  outcomes = [
    {
      id = "W7-02",
      items = ["OP-001", "OP-002"],
      targets = ["CMP-002", "CMP-003", "CMP-019"],
      rationale = "A corrected total alone cannot distinguish a lost switch from a wrong allocation.",
      level = "Analyze",
      requires = ["W7-01"],
      action = "Explain how restricting the input removes one extra vote.",
      criterion = "Identify the row from 18 and predict 3/0 across polls versus 2/0 within 17 under the faulty tally.",
      limit = "The replay models a missing predicate. It does not establish the cause of a live incident.",
    },
    {
      id = "W7-03",
      items = ["OP-001", "OP-002"],
      targets = ["CMP-003", "CMP-019"],
      rationale = "Students can read the faulty function. Ask what would contradict their explanation.",
      level = "Analyze",
      requires = ["W7-02"],
      action = "Contrast a lost switch with a counting error and test both predictions against the same rows.",
      criterion = "Show that B persists and that the faulty replay gives 2/0 where SQL and the working tally give 1/1.",
      limit = "No debugger stop or deployed repair is demonstrated.",
    },
  ],
  activities = [
    {
      id = "predict",
      minutes = 8,
      outcomes = ["W7-02"],
      requires = [],
      task = "Predict the stored choice under two explanations for 2/0.",
      support = "Collect the competing predictions before the replay.",
      supplied = ["The reported 3/0 and 2/0 and an unchanged voter"],
      decisions = ["What observation would rule out each explanation?"],
      results = ["A lost switch predicts A. A tally error permits a stored B."],
      no_operation = "Reason from the reported symptom.",
    },
    {
      id = "compare",
      minutes = 12,
      outcomes = ["W7-02", "W7-03"],
      requires = ["predict"],
      task = "Compare grouped SQL with the inputs to both faulty counts.",
      support = "Supply the grouping query and replay. Ask for predictions before revealing output.",
      supplied = ["Supplied lab example"],
      decisions = ["Which row explains the extra vote?"],
      results = ["Poll 18 adds Ana’s A. Restricting to 17 changes 3/0 to 2/0 while retaining a B."],
      teaching = {
        OP-001 = "guided",
        OP-002 = "guided",
      },
    },
    {
      id = "explain",
      minutes = 10,
      outcomes = ["W7-03"],
      requires = ["compare"],
      task = "Reconcile the working result and the faulty output on identical choices.",
      support = "Ask for a reason to revise the preferred explanation.",
      supplied = ["Supplied lab example"],
      decisions = ["What can the replay establish about the live application?"],
      results = ["The faulty tally credits both votes to A. The working API and tally give 1/1. Identify which observations came from each."],
      teaching = {
        OP-002 = "guided",
      },
    },
  ],
}
