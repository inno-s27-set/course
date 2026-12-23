let contracts = import "../contracts.ncl" in
{
  id | contracts.lab_exercise_id,
  activities | optional | Array contracts.activity | std.array.NonEmpty,
  student | { title | contracts.title, sections | contracts.sections },
}
