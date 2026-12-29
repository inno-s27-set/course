# See reviews/knowledge-pilot.md for the rationale and open questions.
let r = import "../registry.ncl" in
let Expectations = import "knowledge-contract.ncl" in
let propose = fun term actions => { item = term.id, expectation = actions, proposed = true } in
let decisions =
  [
    propose r.concepts.container-writable-layer ["apply"],
    propose r.concepts.named-volume ["recognize", "explain"],
    propose r.principles.restart-preserves-writable-layer ["apply", "explain"],
    propose r.principles.replacement-reuses-mounted-data ["explain"],
    propose r.concepts.loopback-address ["recognize"],
    propose r.concepts.published-port ["explain"],
    propose r.principles.loopback-only-publication ["apply", "explain"],
    propose r.concepts.composite-key ["apply", "explain"],
    propose r.concepts.current-state-and-event-history ["apply"],
    propose r.principles.latest-accepted-update ["apply", "explain"],
    { item = r.principles.moving-preserves-total.id, expectation = "pending" },
    propose r.concepts.test-oracle ["apply", "explain"],
  ] | Expectations
in
let collect = import "knowledge-index.ncl" in
let Quiz = import "../assessment/quiz.ncl" in
let with-quiz = fun plan quiz =>
  let questions = quiz | Quiz in
  if plan.quiz == questions.id then
    plan & { quiz-questions = (import "../contracts.ncl").ordered questions.checks-order questions.checks }
  else
    std.fail_with "Quiz does not match the weekly plan"
in
# These direct imports bypass the Python loader, which verifies each plan's lab directory.
let scheduled = fun entry =>
  let source = entry.spec.lab in
  if std.record.has_field "exercises" source then
    let lab = (import "../labs/schedule.ncl") (std.string.replace "PLAN-" "LAB-" entry.id) source in
    std.record.update "spec" (std.record.update "lab" lab entry.spec) entry
  else
    entry
in
let weeks = [
  { id = "PLAN-01", spec = import "../plans/plan/PLAN-01/plan.ncl" },
  { id = "PLAN-02", spec = with-quiz (import "../plans/plan/PLAN-02/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-02.ncl") },
  { id = "PLAN-03", spec = with-quiz (import "../plans/plan/PLAN-03/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-03.ncl") },
  { id = "PLAN-04", spec = with-quiz (import "../plans/plan/PLAN-04/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-04.ncl") },
  { id = "PLAN-05", spec = with-quiz (import "../plans/plan/PLAN-05/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-05.ncl") },
  { id = "PLAN-06", spec = with-quiz (import "../plans/plan/PLAN-06/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-06.ncl") },
  { id = "PLAN-07", spec = with-quiz (import "../plans/plan/PLAN-07/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-07.ncl") },
  { id = "PLAN-08", spec = with-quiz (import "../plans/plan/PLAN-08/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-08.ncl") },
  { id = "PLAN-09", spec = with-quiz (import "../plans/plan/PLAN-09/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-09.ncl") },
  { id = "PLAN-10", spec = with-quiz (import "../plans/plan/PLAN-10/plan.ncl") (import "../../assessment/quizzes/quiz/QUIZ-10.ncl") },
  { id = "PLAN-11", spec = import "../plans/plan/PLAN-11/plan.ncl" },
]
in
collect decisions (std.array.map scheduled weeks)
