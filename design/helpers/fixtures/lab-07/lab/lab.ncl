let r = import "../../../../registry.ncl" in
let Lab = import "../../../../labs/lab.ncl" in
{
  id = "LAB-07",
  overview = {
    title = "Lab 07 · Lecture Polls",
    purpose = "Trace how a changed choice affects the tally and stored votes.",
    setup = "For the database exercise, use the seeded PostgreSQL database with a read-only account.",
  },
  environment = "Local Lecture Polls with the two-voter seed and a read-only database account.",
  stack = [r.tools.fastapi, r.tools.postgresql],
  minutes = 170,
  routine-minutes = 80,
  exercises = {
    "EX-01" = import "exercises/exercise-01/exercise.ncl",
    "EX-03" = import "exercises/exercise-03/exercise.ncl",
  },
} | Lab
