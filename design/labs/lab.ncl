let contracts = import "../contracts.ncl" in
{
  problem | optional | contracts.problem,
  id | contracts.lab_id,
  environment | contracts.text,
  stack | Array contracts.tool_id | contracts.unique,
  software_requirements | optional | contracts.strings,
  minutes | std.number.PosNat,
  routine_minutes | std.number.Nat | default = 0,
  exercises | Array contracts.lab_exercise_id | std.array.NonEmpty | contracts.unique,
}
