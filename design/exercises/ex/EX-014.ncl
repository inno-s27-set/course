let exercise = import "../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl" in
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
  capabilities = exercise.capabilities,
  activities = exercise.activities,
  outcomes = std.array.map (fun outcome =>
    if std.array.length outcome.requires == 0 then
      outcome & { requires | force = ["W7-03"] }
    else outcome) exercise.outcomes,
}
