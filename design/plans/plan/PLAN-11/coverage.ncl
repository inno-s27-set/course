let claims = import "../../../assumptions/coverage.ncl" in
let c = std.record.map (fun _ value => value.id) (import "../../../registry.ncl").competencies in
let plan = "design/plans/plan/PLAN-11/plan.ncl" in
let exam = "design/assessment/exam.md" in
let grading = "design/assessment/grading.md" in
let assessment = "design/assessment/assessment.md" in
let point = fun loc when_ label =>
  { plan = "PLAN-11", location = loc, timing = when_, anchor = label }
in
let end = point "exam" "week-end" "Scheduled defense completed" in
let review = fun src kind extent targets topic note =>
  {
    through = end,
    source = src,
    evidence = kind,
    status = extent,
    items = targets,
    scope = topic,
    limits = note
  }
in
let replay = [c.run-known-revision, c.reproduce-discrepancy, c.trace-behavior] in
let reasoning = [c.diagnose-discrepancy, c.evaluate-repairs, c.evaluate-check, c.communicate-evidence] in
{
  # Existing CMP:diagnose-discrepancy and CMP:evaluate-check edges cover tracing and test oracles.
  # The replay conditions below belong to this defense only.
  assumptions = [claims.frozen-revision, claims.separate-replay],
  entry = [],
  diagnostics = [],
  reviews = [
    review
      "design/curriculum/weeks.md#L84"
      "planned"
      "complete"
      []
      "Session format"
      "No Week 11 lecture. The individual defense is the scheduled session.",
    review
      (assessment ++ "#L301-L305")
      "planned"
      "complete"
      []
      "Participation and quiz"
      "Session 10 opened with the final quiz. Early passes are excused. Only remaining students defend in session 11.",
    review
      (exam ++ "#L74-L78")
      "authored"
      "partial"
      reasoning
      "Reading and tools"
      "Public practice incident and minimums recommended without a completion deadline. No prior teaching credit.",
    review
      (grading ++ "#L8-L21")
      "authored"
      "partial"
      reasoning
      "Minimums"
      "Investigation and evaluation use submitted evidence. Live independence is a separate provisional judgment.",
    review
      (grading ++ "#L129-L140")
      "authored"
      "partial"
      reasoning
      "Practice questions"
      "Changed input requires following update order. Changed observation requires matching a response to the displayed case. Worked answers leave independent choice unverified.",
    review
      "labs/lab-07/lab/exercises/exercise-04/README.md#L73-L80"
      "authored"
      "partial"
      reasoning
      "Earlier oral practice"
      "A partner changes an input and students predict both outputs aloud. Example inputs and help may supply the decision.",
    review
      "labs/lab-10/lab/exercises/exercise-04/README.md#L7-L17"
      "authored"
      "partial"
      reasoning
      "Earlier investigation"
      "Individual comparison and written justification are requested. A submission alone cannot demonstrate live adaptation.",
    review
      "labs/lab-10/lab/setup.md#L44-L63"
      "authored"
      "partial"
      replay
      "Available prototype commands"
      "Compose and psql reset practice data. The guide matches request IDs to events and supplies a log fallback. No evidence of a frozen student environment.",
    review
      "labs/lab-10/lab/setup.md#L65-L81"
      "authored"
      "partial"
      replay
      "Repair copies"
      "Patch and rebuild commands use separate copies and fresh data. Retention instructions extend to submission only.",
    review
      "design/plans/plan/PLAN-11/brief.md#L12-L28"
      "authored"
      "unavailable"
      replay
      "Defense workspace"
      "No separate exercise or verified Week 11 starter, restore command or frozen fixture. Replay capability remains unverified.",
    review
      (assessment ++ "#L141-L146")
      "planned"
      "partial"
      reasoning
      "Sampling"
      "One trace and one changed condition per student. No guarantee that every fault family or quality scenario is sampled.",
    review
      (grading ++ "#L68-L75")
      "planned"
      "partial"
      reasoning
      "Hint boundary"
      "A neutral reminder preserves independent credit. If a hint supplies the decision, record it and seek fresh evidence. No observed student results supplied.",
    review
      "assessment/exam.md#L42-L48"
      "planned"
      "partial"
      reasoning
      "Candidate follow-ups"
      "Changed inputs and observations are candidates. A debugger prompt is optional. No assigned variant inferred.",
    review
      "assessment/exam.md#L62-L68"
      "planned"
      "partial"
      replay
      "Rehearsal"
      "Separate repair trials, preserved submissions and resettable defense instances require rehearsal.",
    review
      (exam ++ "#L109-L128")
      "planned"
      "partial"
      reasoning
      "Provisional timing"
      "Five minutes for evidence and one for recording and transition. Reserve time is shared. Capacity has not been demonstrated.",
    review
      "external/swp_26/Assignment_06.md#L255-L263"
      "planned"
      "partial"
      [c.communicate-evidence]
      "Technical handover"
      "Customer confirmation and handover scope extend beyond the defense. No prior student proficiency inferred.",
  ],
}
