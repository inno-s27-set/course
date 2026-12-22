let exercise = import "../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl" in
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
  capabilities = exercise.capabilities,
  activities = exercise.activities,
  outcomes = exercise.outcomes,
}
