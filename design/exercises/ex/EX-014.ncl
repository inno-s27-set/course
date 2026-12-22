{
  title = "Compare two repairs",
  description = m%"
    Evaluate two candidate functions against a per-choice rule.
    Students can already predict the counts for a pair and run a Python example.
    Vary the input after the first verdict to check transfer.

    Use the [pinned lab](../../../labs/README.md#instructor-checkout) for instructions, checks and reset.
    The [investigation budget](../../constraints/con/CON-007.md) includes help and evidence collection.
  "%,
  lab = "lab-07",
  implementation = "implemented",
  directory = "lab/exercises/exercise-03",
  capabilities = {
    pair = "Each candidate receives a fresh copy of the same chosen pair of current choices. Both return 1/1 for B and A.",
    verdict = "For two matching votes, the working function credits both to that choice while the alternative still splits them evenly. Report total and per-choice checks separately.",
  },
  outcomes = [
    {
      id = "W7-04",
      items = ["OP-002"],
      targets = ["CMP-004", "CMP-005"],
      rationale = "A shared result on one pair leaves the other cases unresolved.",
      level = "Evaluate",
      requires = ["W7-03"],
      action = "Run both candidates from equivalent inputs and justify a verdict for each.",
      criterion = "Show a compliant count and a violation that preserves the total.",
      limit = "A function-level comparison cannot verify storage, deployment or poll filtering.",
    },
    {
      id = "W7-05",
      items = ["OP-002"],
      targets = ["CMP-006"],
      rationale = "The visible example supplies a distinguishing case. Separate copying it from selecting another input.",
      level = "Evaluate",
      requires = ["W7-03"],
      action = "Choose a changed case and explain the limits of a passing check.",
      criterion = "Predict both outputs for a new pair, compare with the observations and explain what remains untested.",
      limit = "Record partner suggestions and supplied cases separately from independent choices.",
    },
  ],
  activities = [
    {
      id = "choose",
      minutes = 7,
      outcomes = ["W7-04", "W7-05"],
      requires = [],
      task = "Choose a pair that separates the candidates. Predict the rule and both outputs.",
      support = "Record whether the two-B example supplied the decision.",
      supplied = ["Both functions and the original 1/1 result"],
      decisions = ["Which input exposes an even split that preserves the total?"],
      results = ["Two A votes require 2/0 while the split gives 1/1."],
      no_operation = "Predict before running either function.",
    },
    {
      id = "judge",
      minutes = 10,
      outcomes = ["W7-04", "W7-05"],
      requires = ["choose"],
      task = "Compare observed and expected counts for each function and rerun the selected candidate.",
      support = "Ask for a verdict against the rule for each candidate.",
      supplied = ["Supplied lab example"],
      decisions = ["Which result passes the total check and fails the per-choice check?"],
      results = ["The even split fails on a matching pair. The working function passes the tested cases."],
      teaching = {
        OP-002 = "guided",
      },
    },
    {
      id = "vary",
      minutes = 8,
      outcomes = ["W7-05"],
      requires = ["judge"],
      task = "Predict both outputs for a partner’s changed input and justify a check.",
      support = "Record any suggestion that supplied the check.",
      supplied = ["A partner-selected input"],
      decisions = ["What does another passing example leave open?"],
      results = ["Explain the observed counts and the limits of the sample. Exclude claims about API behavior."],
      teaching = {
        OP-002 = "guided",
      },
    },
  ],
}
