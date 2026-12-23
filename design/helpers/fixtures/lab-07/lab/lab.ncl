let r = import "../../../../registry.ncl" in
let Lab = import "../../../../labs/lab.ncl" in
{
  id = "LAB-07",
  environment = "Local Lecture Polls with the two-voter seed and a read-only database account.",
  stack = [r.tools.fastapi, r.tools.postgresql],
  minutes = 170,
  routine_minutes = 80,
  exercises = ["EX-01", "EX-03"],
} | Lab
