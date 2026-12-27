let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-10/plan.ncl" in
let lecture = "lectures/lecture-10/session.ncl" in
let ex = fun n => "labs/lab-10/lab/exercises/exercise-0%{n}/README.md" in
let point = fun loc label => { plan = "PLAN-10", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-10" & { timing = "quiz-start" } in
let end = point "exam" "Week 10 boundary" & { timing = "week-end" } in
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
let exam = "design/assessment/exam.md" in
let grading = "design/assessment/grading.md" in
let patches = "labs/lab-10/lab/exercises/exercise-04/" in
let opening = [c.trace-behavior, c.reconcile-metric, c.judge-compliance, c.interpret-ci-run] in
let diagnosis = [c.reproduce-discrepancy, c.trace-behavior, c.diagnose-discrepancy] in
let repair = [c.evaluate-check, c.evaluate-repairs, c.judge-compliance] in
{
  assumptions = [claims.trace-handler, claims.compare-repairs],
  entry = [],
  diagnostics = [],
  reviews = [
    review
      start
      (ex "1" ++ "#submission")
      "authored"
      "partial"
      opening
      "Quiz handover"
      "Submit before investigation. EX-01 and the opening quiz describe one sitting.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-10.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Final quiz"
      "Four Week 9 actions and Week 8 CI recall. Cross-service tracing extends the single-process example.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-10.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Question evidence"
      "Coverage table only. No actual stimuli or alternatives.",
    review
      end
      (lecture ++ " · focus")
      "authored"
      "unavailable"
      diagnosis
      "Lecture"
      "No incident walkthrough or supporting slides beyond the focus.",
    review
      end
      (exam ++ "#L13-L26")
      "planned"
      "partial"
      repair
      "References"
      "Requirements read during the investigation. References and visible changes allowed. No earlier reading deadline. Individual work without peers or AI.",
    review
      end
      "labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check"
      "authored"
      "partial"
      repair
      "Prior preparation"
      "Earlier practice supplies an example input and patch commands. Independent selection and separate workspace management remain uncertain.",
    review
      end
      (grading ++ "#L81-L109")
      "authored"
      "partial"
      repair
      "Practice reading"
      "Illustrates alternative explanations and comparison from equal seeds. Requires interpreting update order. No guaranteed completion or equivalence to the prototype.",
    review
      end
      "labs/lab-10/README.md#run-the-prototype"
      "authored"
      "partial"
      [c.run-known-revision, t.docker-compose.id]
      "Working starter"
      "Dev setup, build and test commands provided. A working start precedes fault injection.",
    review
      end
      "labs/lab-10/backend/presentation/http.py#L55-L70"
      "authored"
      "partial"
      diagnosis
      "Correlation"
      "Response and event share ID and revision. Background delivery can fail independently.",
    review
      end
      "labs/lab-10/backend/application/use_cases.py#L51-L53"
      "authored"
      "partial"
      diagnosis
      "Results boundary"
      "Distinguish repository inputs from computed output.",
    review
      end
      "labs/lab-10/backend/infrastructure/postgres.py#L78-L84"
      "authored"
      "partial"
      diagnosis
      "Stored choices"
      "Poll-filtered current choices feed the calculation.",
    review
      end
      "labs/lab-10/backend/tests/test_app.py#L50-L76"
      "authored"
      "partial"
      repair
      "Existing check"
      "Changed vote, stored choices and results sampled. No explicit designation as the assigned incomplete exam check.",
    review
      end
      (patches ++ "change.patch#L1-L8")
      "authored"
      "partial"
      repair
      "Fault"
      "Prototype change targets the tally function. No claim about the final assigned incident.",
    review
      end
      (patches ++ "candidate-a.patch#L1-L8")
      "authored"
      "partial"
      repair
      "First candidate"
      "Apply to the faulty copy and compare with requirements.",
    review
      end
      (patches ++ "candidate-b.patch#L1-L12")
      "authored"
      "partial"
      repair
      "Second candidate"
      "Use a separate faulty copy and the same initial data.",
    review
      end
      (exam ++ "#L86-L99")
      "planned"
      "partial"
      diagnosis
      "Timing"
      "15-minute quiz followed by 165 flexible minutes. The timing sheet cannot prove exact operation order.",
    review
      end
      "assessment/exam.md#L50-L65"
      "planned"
      "partial"
      repair
      "Sitting preparation"
      "Variant isolation, reset and receipt rehearsal proposed. Assigned package and live submission service unverified.",
    review
      end
      (exam ++ "#L61-L74")
      "planned"
      "partial"
      repair
      "Optional early defense"
      "Only after submission if a slot exists. No universal Week 10 changed-case defense assumed.",
    review
      end
      "external/swp_26/Assignment_03.md#L81"
      "planned"
      "partial"
      [c.communicate-evidence]
      "Software Project"
      "Historical bug report template expectation. Exam report prompts do not require creating an issue.",
  ],
}
