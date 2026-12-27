let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-09/plan.ncl" in
let lecture = "lectures/lecture-09/session.ncl" in
let point = fun loc label => { plan = "PLAN-09", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-09" & { timing = "quiz-start" } in
let end = point "lab" "Week 9 boundary" & { timing = "week-end" } in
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
let timing = r.concepts.measurement-boundary.id in
let obs = "design/plans/observability.md" in
let quality = "design/plans/quality.md" in
let trial = "external/swp_26/Assignment_06.md" in
let opening = [c.interpret-ci-run, c.evaluate-check, c.judge-compliance, c.evaluate-repairs, c.inspect-stored-state] in
let trace = [t.openobserve.id, c.trace-behavior, c.reconcile-metric] in
let load = [timing, c.judge-compliance, c.reconcile-metric] in
{
  assumptions = [claims.trace-timeout, claims.stale-revision, claims.stopped-service],
  entry = [],
  diagnostics = [],
  reviews = [
    review
      start
      "assessment/quizzes/quiz/QUIZ-09.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Opening quiz"
      "Four Week 8 decisions and Week 7 vote selection. Earlier prescribed repairs leave independent selection uncertain.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-09.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Question evidence"
      "Blueprint only. No actual alternatives or stimuli.",
    review
      end
      (lecture ++ " · focus")
      "authored"
      "unavailable"
      trace
      "Lecture"
      "Focus statement only. No dashboard, log extract or trace timeline to inspect.",
    review
      end
      (obs ++ "#L3-L4")
      "authored"
      "partial"
      trace
      "Reading"
      "Linked passages lack a scheduled completion point. No earlier teaching credit.",
    review
      end
      "wiki/observability.md#L10-L43"
      "authored"
      "partial"
      trace
      "Telemetry passage"
      "Explains pre-dispatch IDs, ingestion delay, repeated errors and nested spans. Requires matching deployment and time window.",
    review
      end
      "wiki/examples/wrong-temperature.md#L9-L25"
      "authored"
      "partial"
      [c.trace-behavior]
      "Worked correlation"
      "Two same-second requests distinguished by response ID. Timeout without response requires a different ID source.",
    review
      end
      (quality ++ "#L3-L10")
      "authored"
      "partial"
      load
      "Quality reading"
      "Linked examples have no deadline. The latency target is illustrative.",
    review
      end
      "wiki/quality.md#L25-L48"
      "authored"
      "partial"
      load
      "Workload passage"
      "Compares bursts with spaced starts and includes timeouts. Requires checking missing starts and computing fractions.",
    review
      end
      "wiki/testing.md#L40-L49"
      "authored"
      "partial"
      [timing]
      "Timing passage"
      "Client transfer and handler duration use different endpoints. No scheduled reading credit.",
    review
      end
      "wiki/examples/wrong-file.md#L20-L28"
      "authored"
      "partial"
      load
      "Content check"
      "Timely status alone misses incorrect bodies. The download example has a different workload.",
    review
      end
      (quality ++ "#L12-L47")
      "planned"
      "partial"
      load
      "Closed-poll report"
      "Illustration only. Ten sessions, 100 ms spacing and 1,000 measured starts. Correct complete bodies within 500 ms qualify. 989 falls short of 990. Omitting two timeouts reverses the verdict.",
    review
      end
      "design/plans/plan/PLAN-09/brief.md · EX@LAB-09//EX-01–04"
      "authored"
      "partial"
      (trace @ load)
      "Draft prompts"
      "No implementation, query, client invocation, dashboard snapshots or dispatch log. Within-exercise order unresolved.",
    review
      end
      "labs/lab-09/lab/lab.ncl · software-requirements"
      "planned"
      "partial"
      trace
      "Starter requirements"
      "Shared identifiers, events, filters and dispatch times requested. No student instrumentation or load generator required.",
    review
      end
      "design/delivery/full-pilot.md#L68-L70"
      "authored"
      "unavailable"
      load
      "Pilot"
      "Executable results endpoint, seeded workload and test missing. Cannot verify actual dispatch spacing or outcomes.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-10.ncl · checks 1–4"
      "planned"
      "partial"
      (trace @ [c.judge-compliance])
      "Session 10"
      "Cross-service tracing, distinct failures, dashboard discrepancy and reliability verdict. Single-process tracing alone leaves transfer uncertain.",
    review
      end
      "design/assessment/exam.md#L23-L31"
      "planned"
      "partial"
      [c.trace-behavior, c.diagnose-discrepancy]
      "Exam transfer"
      "Match evidence across a boundary for the same input and distinguish explanations. No mandated telemetry tool.",
    review
      end
      "assessment/exam.md#L7-L14"
      "planned"
      "partial"
      [c.reconcile-metric]
      "Candidate case"
      "Distinct entities and option counts use different units. No fixed timeout assessment identified.",
    review
      end
      (trial ++ "#L181-L206")
      "planned"
      "partial"
      [c.communicate-evidence]
      "Software Project"
      "Historical customer trial support. No specified staging latency target or prior proficiency inferred.",
  ],
}
