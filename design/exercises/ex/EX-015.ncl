let exercise = import "../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl" in
{
  title = "Run and verify the application",
  description = m%"
    Start the supplied revision and verify the two draft polls before changing any votes.
    Match the browser request to a local event to check which run produced the page.
  "%,
  lab = "lab-07",
  implementation = "implemented",
  directory = "lab/exercises/exercise-01",
  capabilities = exercise.capabilities,
  activities = exercise.activities,
  outcomes = exercise.outcomes,
}
