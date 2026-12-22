let plan = import "../../design/plans/plan/PLAN-007/plan.ncl" in
let material = import "lecture.ncl" in
{
  document_title = material.document_title,
  slides = material.slides,
  plan_id = "PLAN-007",
  problem_id = plan.problem_id,
  question = plan.problem,
  topic = plan.notes,
  exercises = std.array.map (fun a => a.exercise) plan.activities,
  lecture = plan.lecture & {
    # Replace the activity array with the enriched records.
    activities | force = std.array.map
      (fun a => a & material.sections."%{a.id}")
      plan.lecture.activities,
  },
}
