let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-06/plan.ncl" in
let lecture = "lectures/lecture-06/session.ncl" in
let point = fun loc label => { plan = "PLAN-06", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-06" & { timing = "quiz-start" } in
let end = point "lab" "Week 6 boundary" & { timing = "week-end" } in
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
let opening = [c.verify-access-rule, c.trace-behavior, c.diagnose-discrepancy] in
let trace = [c.trace-behavior, c.explain-transformation, c.locate-code, t.python-debugger.id] in
let stack = [t.fastapi.id, t.openobserve.id, t.pytest.id, c.inspect-stored-state] in
{
  assumptions = [claims.inspect-caller],
  entry = [],
  diagnostics = [],
  reviews = [
    review
      start
      "assessment/quizzes/quiz/QUIZ-06.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Opening quiz"
      "Four Week 5 decisions and one Week 4 trace. Prescribed teacher roles leave independent case selection uncertain.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-06.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Question evidence"
      "Blueprint only. Actual prompts and alternatives unavailable.",
    review
      end
      (lecture ++ " · focus")
      "authored"
      "unavailable"
      trace
      "Lecture"
      "Only a focus statement. No code walkthrough or ordered activities.",
    review
      end
      "design/delivery/trace-vote.md#L227-L228"
      "authored"
      "partial"
      trace
      "Student reading"
      "No scheduled completion point identified. Linked passages receive no prior teaching credit.",
    review
      end
      "wiki/backend.md#L3-L36"
      "authored"
      "partial"
      trace
      "Debugger passage"
      "Explains repeatable requests, frame selection and separate committed reads. Assumes route matching and target process identification.",
    review
      end
      "wiki/examples/wrong-temperature.md#L29-L42"
      "authored"
      "partial"
      trace
      "Worked trace"
      "Compare predicted and observed service values on a private replay with its own ID. Requires matching builds and inputs.",
    review
      end
      "design/delivery/trace-vote.md#L262-L279"
      "planned"
      "partial"
      trace
      "Local workflow"
      "Proposed single-worker launch and staging log comparison use a count example. No confirmed Week 6 launch configuration.",
    review
      end
      "design/delivery/trace-vote.md#L287-L296"
      "planned"
      "partial"
      trace
      "Transfer limit"
      "Wrong-choice diagnosis is separate from the status decision. Its proposed branch cannot identify the Week 6 defect.",
    review
      end
      "design/plans/plan/PLAN-06/brief.md · EX@LAB-06//EX-01–04"
      "authored"
      "partial"
      (trace @ stack)
      "Draft prompts"
      "No implementation, API contract, patch, seed reset, test command or assertions. Exercise sections do not establish operation order.",
    review
      end
      "labs/lab-06/lab/lab.ncl · software-requirements"
      "planned"
      "partial"
      stack
      "Starter requirements"
      "Handler, staging events and resettable tests requested. Tool listing alone cannot establish pytest practice.",
    review
      end
      "design/delivery/full-pilot.md#L30-L33"
      "authored"
      "unavailable"
      [t.fastapi.id, t.openobserve.id]
      "Pilot"
      "No executable handler or ID propagation in the pilot specification. Cross-environment correlation remains unverified.",
    review
      end
      "design/competencies/README.md#L236-L243"
      "planned"
      "partial"
      [t.python-debugger.id]
      "Formative check"
      "Changed request and student breakpoint choice. Guided participation does not establish independent proficiency.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-07.ncl · checks 1–4"
      "planned"
      "partial"
      trace
      "Session 7"
      "Predict a branch, choose a caller inspection point, trace handler to service and identify the incorrect decision. Explicit prediction practice uncertain.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-08.ncl · check 5"
      "planned"
      "partial"
      [c.explain-transformation]
      "Session 8"
      "Valid-vote branch prediction recurs.",
    review
      end
      "assessment/exam.md#L42-L47"
      "planned"
      "partial"
      [t.python-debugger.id]
      "Defense transfer"
      "Candidate fresh-vote pause and caller inspection. No fixed status item identified.",
    review
      end
      (plan ++ " · swp, limit")
      "planned"
      "partial"
      [c.trace-behavior, c.judge-compliance]
      "Software Project"
      "Historical maintenance and architecture expectations. No prior proficiency or Week 6 architecture authorship assumed.",
  ],
}
