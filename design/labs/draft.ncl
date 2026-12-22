let contracts = import "../contracts.ncl" in
{
  id | contracts.lab_exercise_id,
  student | { title | contracts.title, sections | contracts.sections },
}
