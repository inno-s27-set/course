let exercise = import "../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl" in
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
  capabilities = exercise.capabilities,
  activities = exercise.activities,
  outcomes = std.array.map (fun outcome =>
    if std.array.length outcome.requires == 0 then
      outcome & { requires | force = ["W7-01"] }
    else outcome) exercise.outcomes,
}
