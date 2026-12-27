let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-08/plan.ncl" in
let lecture = "lectures/lecture-08/session.ncl" in
let point = fun loc label => { plan = "PLAN-08", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-08" & { timing = "quiz-start" } in
let end = point "lab" "Week 8 boundary" & { timing = "week-end" } in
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
let oracle = r.concepts.test-oracle.id in
let latest = r.principles.latest-accepted-update.id in
let total = r.principles.moving-preserves-total.id in
let grading = "design/assessment/grading.md" in
let opening = [c.inspect-stored-state, c.reconcile-metric, c.diagnose-discrepancy, c.evaluate-check, c.explain-transformation] in
let ci = [c.interpret-ci-run, c.judge-compliance, t.github-actions.id] in
let checks = [oracle, total, latest, c.evaluate-check, c.evaluate-repairs] in
{
  assumptions = [claims.inspect-workflow, claims.distinguish-tallies],
  entry = [],
  diagnostics = [],
  reviews = [
    review
      start
      "assessment/quizzes/quiz/QUIZ-08.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Opening quiz"
      "Four Week 7 actions and Week 6 branch prediction. Week 8 lecture and lab follow this check.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-08.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Quiz items"
      "Blueprint only. Actual inputs and alternatives unavailable.",
    review
      end
      (lecture ++ " · focus")
      "authored"
      "unavailable"
      (ci @ checks)
      "Lecture"
      "No slide sequence, workflow report or unit and browser demonstration beyond the focus.",
    review
      end
      "design/delivery/evaluate-evidence.md#L13-L14"
      "authored"
      "partial"
      checks
      "Reading"
      "Student passages linked without a scheduled completion point. No prior teaching credit.",
    review
      end
      "wiki/testing.md#L52-L86"
      "authored"
      "partial"
      (ci @ checks)
      "Test boundaries"
      "Explains static checks, test scope and skipped execution. Assumes revision matching and reading expected values.",
    review
      end
      "wiki/examples/wrong-file.md#L20-L28"
      "authored"
      "partial"
      [c.judge-compliance, oracle]
      "Worked investigation"
      "Requires comparing file contents and counting qualifying outcomes. Timely HTTP success alone misses a wrong file.",
    review
      end
      "design/delivery/evaluate-evidence.md#L18-L42"
      "planned"
      "partial"
      checks
      "Assertion comparison"
      "Four runs proposed. Appended vote is prediction only. Correct counts can still hide a change to the wrong voter.",
    review
      end
      (grading ++ "#L95-L109")
      "authored"
      "partial"
      checks
      "Practice repair table"
      "Reverse order separates greatest from latest. Expected counts are calibration evidence. No student execution established.",
    review
      end
      "design/delivery/evaluate-evidence.md#L46-L53"
      "planned"
      "partial"
      checks
      "Support and order"
      "Proposal asks for independent prediction and a no-switch control. Draft EX-04 supplies directions and omits that control.",
    review
      end
      "design/plans/plan/PLAN-08/brief.md · EX@LAB-08//EX-01–04"
      "authored"
      "partial"
      (ci @ checks)
      "Draft prompts"
      "No implementation, commands, actual workflow, reports, patches or reset instructions. Within-exercise timing unresolved.",
    review
      end
      "labs/lab-08/lab/lab.ncl · software-requirements"
      "planned"
      "partial"
      [t.pytest.id, t.browser.id, t.openobserve.id]
      "Starter"
      "Browser journey, staging events and two repairs requested. Stack names alone cannot establish tool practice.",
    review
      end
      "design/delivery/full-pilot.md#L39-L41"
      "authored"
      "unavailable"
      ci
      "CI pilot"
      "No executable changed-vote workflow test or contrasting runs.",
    review
      end
      "design/delivery/full-pilot.md#L60-L61"
      "authored"
      "unavailable"
      checks
      "Local pilot"
      "Executable variants and assertions missing.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-09.ncl · checks 1–4"
      "planned"
      "partial"
      (ci @ checks)
      "Session 9"
      "Identify executed journeys, missed violations, release compliance and supported repairs.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-10.ncl · check 5"
      "planned"
      "partial"
      [c.interpret-ci-run]
      "Session 10"
      "Workflow journey identification recurs.",
    review
      end
      "design/assessment/exam.md#L32-L40"
      "planned"
      "partial"
      checks
      "Exam transfer"
      "Choose a separating input and adapt the check independently. Prescribed directions alone cannot demonstrate this.",
    review
      end
      "assessment/exam.md#L34-L42"
      "planned"
      "partial"
      checks
      "Defense pilot"
      "Changed-input prediction proposed. No fixed vote-counting item established.",
    review
      end
      "external/swp_26/Assignment_04.md#L161-L184"
      "planned"
      "partial"
      ci
      "Software Project"
      "Historical quality gates and relevant automated tests. No incoming diagnostic or confirmed future requirement.",
  ],
}
