let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let plan = "design/plans/plan/PLAN-07/plan.ncl" in
let point = fun loc label => { plan = "PLAN-07", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-07" & { timing = "quiz-start" } in
let end = point "lab" "Week 7 boundary" & { timing = "week-end" } in
let review = fun pos src kind extent targets topic note =>
  {
    through = pos,
    source = src,
    evidence = kind,
    status = extent,
    items = targets,
    scope = topic,
    limits = note
  }
in
let key = r.concepts.composite-key.id in
let state = r.concepts.current-state-and-event-history.id in
let latest = r.principles.latest-accepted-update.id in
let move = r.principles.moving-preserves-total.id in
let oracle = r.concepts.test-oracle.id in
let pilot = "design/curriculum/week-7.md" in
let opening = [c.explain-transformation, c.locate-code, c.trace-behavior, c.diagnose-discrepancy, c.verify-access-rule] in
let counts = [key, state, latest, move, oracle, c.inspect-stored-state] in
let repairs = [c.evaluate-check, c.evaluate-repairs, c.judge-compliance] in
{
  assumptions = [claims.correlate-request, claims.locate-handler],
  entry = [],
  diagnostics = [],
  reviews = [
    review
      start
      "assessment/quizzes/quiz/QUIZ-07.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Opening quiz"
      "Four Week 6 demands and Week 5 ownership. Reading a trace does not establish live stepping.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-07.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Quiz items"
      "Blueprint only. Actual stimuli and alternatives unavailable.",
    review
      end
      "design/delivery/trace-vote.md#L321-L332"
      "authored"
      "partial"
      counts
      "Reading"
      "Prediction before exercise 2 proposed. No completion deadline for the linked passages.",
    review
      end
      "wiki/database.md#L5-L66"
      "authored"
      "partial"
      counts
      "Database passage"
      "Keys, state and replacement require distinguishing identity and accepted order. No scheduled reading credit.",
    review
      end
      "wiki/examples/meal-counts.md#L3-L15"
      "authored"
      "partial"
      counts
      "Meal example"
      "Correct total and wrong allocation require checking the passenger within the flight.",
    review
      end
      "lectures/lecture-07/fixture.sql#L1-L10"
      "authored"
      "partial"
      counts
      "Lecture fixture"
      "Two Sams and two polls. Standalone current_votes table differs from the app’s current_choices.",
    review
      end
      "labs/lab-07/backend/presentation/http.py#L35-L46"
      "authored"
      "partial"
      [c.trace-behavior]
      "Correlation"
      "Header and JSON event identify an exchange. No guarantee of unaided route discovery.",
    review
      end
      "labs/lab-07/backend/infrastructure/postgres.py#L82-L87"
      "authored"
      "partial"
      counts
      "Working selection"
      "Repository filters by poll before passing choices to the tally.",
    review
      end
      "labs/lab-07/backend/domain/rules.py#L57-L61"
      "authored"
      "partial"
      counts
      "Working allocation"
      "Both buckets start at zero. Increment by actual choice.",
    review
      end
      "labs/lab-07/docs/functional-requirements/fr/FR-005.md#behavior"
      "authored"
      "partial"
      repairs
      "Acceptance rule"
      "After closure include zero counts and only current votes from this poll.",
    review
      end
      "labs/lab-07/lab/exercises/exercise-03/change.patch#L1-L17"
      "authored"
      "partial"
      repairs
      "Replay fault"
      "Unfiltered choices and assignment to A are separate defects.",
    review
      end
      "labs/lab-07/lab/exercises/exercise-03/candidate-a.patch#L1-L9"
      "authored"
      "partial"
      repairs
      "First repair"
      "Restores selection only. Total can pass while the split fails.",
    review
      end
      "labs/lab-07/lab/exercises/exercise-04/candidate-b.patch#L1-L12"
      "authored"
      "partial"
      repairs
      "Candidate comparison"
      "An even split for every pair agrees with the visible mixed case. Function tests exclude storage and routing.",
    review
      end
      "assessment/exam.md#L34-L45"
      "planned"
      "partial"
      repairs
      "Defense pilot"
      "Predict both repairs on changed evidence. Candidate cases do not establish the assigned exam task.",
    review
      end
      (pilot ++ "#L38-L49")
      "planned"
      "partial"
      repairs
      "Grading boundary"
      "Local replay and function checks cannot establish deployed behavior. Submitted checker and report workflow remain separate.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-08.ncl · checks 1–4"
      "planned"
      "partial"
      counts
      "Session 8"
      "Select latest votes, count choices, explain a misleading total and choose a distinguishing input.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-09.ncl · check 5"
      "planned"
      "partial"
      [c.inspect-stored-state]
      "Session 9"
      "Latest vote selection recurs.",
    review
      end
      "design/assessment/exam.md#L32-L40"
      "planned"
      "partial"
      repairs
      "Exam transfer"
      "Independent patch comparison and adapted check required. Visible examples leave independent case design uncertain.",
    review
      end
      "external/swp_26/Process_Requirements.md#L62-L70"
      "planned"
      "partial"
      repairs
      "Software Project"
      "Historical criteria must be observable and testable. No incoming proficiency established.",
  ],
}
