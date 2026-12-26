let r = import "../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-09/plan.ncl" in
let lecture = "lectures/lecture-09/session.ncl" in
let ex = fun n => "labs/lab-09/lab/exercises/exercise-0%{n}/exercise.ncl" in
let point = fun loc label => { plan = "PLAN-09", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-09" & { timing = "quiz-start" } in
let end = point "lab" "Week 9 boundary" & { timing = "week-end" } in
let event = fun pos src target role_ level aid task help =>
  {
    at = pos,
    source = src,
    item = target,
    role = role_,
    performance = level,
    guidance = aid,
    scope = task,
    support = help,
    evidence = "planned"
  }
in
let quiz = fun n target level task =>
  event
    start
    "assessment/quizzes/quiz/QUIZ-09.ncl · check %{n}"
    target
    "check"
    level
    "independent"
    task
    "Printed choices under design/assessment/assessment.md#L166-L178. No tool execution."
in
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
let practice = fun n target action level aid task help =>
  let section = if action == "check" then "Evidence check" else "Draft exercise" in
  event
    (point "lab" section & { exercise = "EX-0%{n}", timing = "unknown" })
    (ex n ++ " · " ++ section)
    target
    action
    level
    aid
    task
    help
  & { evidence | force = "authored" }
in
let timing = r.concepts.measurement-boundary.id in
let unit = { unresolved = "Identify the counting unit and group its records by ID" } in
let id = { unresolved = "Correlate a client attempt with service events by request ID" } in
let missing = { unresolved = "Distinguish missing telemetry from an absent request" } in
let dispatch = { unresolved = "Compare actual dispatch spacing with the workload schedule" } in
let fraction = { unresolved = "Compare an unrounded success fraction with an inclusive threshold" } in
let obs = "design/plans/observability.md" in
let quality = "design/plans/quality.md" in
let trial = "external/swp_26/Assignment_06.md" in
let opening = [c.interpret-ci-run, c.evaluate-check, c.judge-compliance, c.evaluate-repairs, c.inspect-stored-state] in
let trace = [t.openobserve.id, c.trace-behavior, c.reconcile-metric] in
let load = [timing, c.judge-compliance, c.reconcile-metric] in
let comparison = point "lab" "First request comparison" & { exercise = "EX-02", timing = "unknown" } in
{
  # Draft exercises have no scheduled operations. Prose alone cannot order them.
  operations = [],
  readings = [],
  entry = [],
  diagnostics = [],
  assumptions = [
    { item = c.trace-behavior, source = plan ++ " · requires", scope = "Prior staging and handler work expected. Timeout correlation without a response remains unverified." },
    { item = t.git.id, source = obs ++ "#L111-L115", scope = "Select a revision check only if evidence suggests stale deployment." },
    { item = t.docker.id, source = obs ++ "#L111-L115", scope = "Select a service check if evidence suggests a stopped service. No universal Docker requirement." },
  ],
  intrinsic = [
    {
      item = c.reconcile-metric,
      requires = [
        {
          item = unit,
          performance = "apply",
          source = "design/competencies/cmp/reconcile-metric.md#L12-L18",
          reason = "Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity.",
        }
      ],
    }
  ],
  events = [
    quiz "1" c.interpret-ci-run "apply" "Determine which journeys ran",
    quiz "2" c.evaluate-check "apply" "Identify a violation missed by passing tests",
    quiz "3" c.judge-compliance "apply" "Judge release acceptance against supplied criteria",
    quiz "4" c.evaluate-repairs "apply" "Select the repair supported by the tests",
    quiz "5" c.inspect-stored-state "apply" "Select the latest vote per voter",
    event
      (point "lecture" "One attempt versus frequency")
      (lecture ++ " · focus")
      unit
      "assume"
      "recognize"
      "unknown"
      "Distinguish repeated events from separate requests"
      "Needed to compare logs, dashboard and trace.",
    event
      (point "lecture" "Slow request")
      (obs ++ "#L68-L81")
      { unresolved = "Aggregate, log event and trace span" }
      "introduce"
      "explain"
      "guided"
      "Choose evidence for frequency, occurrence or duration"
      "Proposed timeline of handler and database call. Cross-service tracing is an extension.",
    practice "1" t.openobserve.id "practise" "procedure" "unknown" "Open the staging event stream" "Client and closed poll supplied. No command.",
    practice
      "1"
      { unresolved = "Select the deployment, poll and observation window" }
      "check"
      "procedure"
      "unknown"
      "Verify host, poll ID and time range"
      "Before the two requests.",
    event
      comparison
      (obs ++ "#L101-L102")
      t.openobserve.id
      "demonstrate"
      "procedure"
      "guided"
      "Filter by the successful request ID"
      "Query and response match proposed.",
    event
      comparison
      (obs ++ "#L104-L109")
      c.trace-behavior
      "practise"
      "apply"
      "independent"
      "Choose the next observation for a timeout"
      "Proposal supplies only symptom and question. Draft gives the ID strategy.",
    practice "2" id "practise" "procedure" "guided" "Find the timed-out attempt" "Use the client ID recorded before dispatch when response headers are absent.",
    practice "2" c.trace-behavior "check" "apply" "unknown" "Show events for both attempts" "Same closed poll, successful request and timeout.",
    practice "2" missing "check" "explain" "unknown" "Bound the conclusion from an empty search" "No fallback procedure in the prompt.",
    practice "3" c.reconcile-metric "practise" "procedure" "guided" "Align dashboard and event filters" "Interval and poll specified. Snapshots referenced.",
    practice "3" unit "practise" "apply" "guided" "Group error records by request ID" "Compare grouped records with final client outcomes.",
    practice "3" c.reconcile-metric "check" "explain" "unknown" "Explain distinct failures versus error records" "Report both counts. No actual snapshot supplied.",
    practice "4" dispatch "practise" "apply" "guided" "Check spacing against recorded starts" "100 ms setting given. Configuration alone cannot establish achieved load.",
    practice "4" timing "practise" "apply" "unknown" "Identify the start and end of timing" "Client report referenced.",
    practice "4" fraction "assume" "apply" "unknown" "Compare outcomes with 99%" "Threshold supplied. Denominator must include timeouts and other failures.",
    practice "4" c.judge-compliance "check" "apply" "unknown" "Justify the verdict and workload scope" "Show denominator and handling of failures.",
    event
      end
      (plan ++ " · check")
      c.trace-behavior
      "check"
      "apply"
      "unknown"
      "Match fresh request events"
      "Staff instrumentation and seeded activity.",
    event
      end
      (plan ++ " · check")
      c.reconcile-metric
      "check"
      "explain"
      "unknown"
      "Explain the deduplicated failure count"
      "No query authoring specified.",
    event
      end
      (plan ++ " · check")
      c.judge-compliance
      "check"
      "apply"
      "unknown"
      "Justify the performance verdict"
      "Use tested workload, measurement boundary and every attempt.",
    event
      (point "software-project" "Customer trial" & { timing = "unknown" })
      (trial ++ "#L198-L206")
      c.communicate-evidence
      "practise"
      "apply"
      "unknown"
      "Record customer use and turn reported problems into traceable actions"
      "Historical trial expectation. Telemetry can support follow-up without establishing the customer's experience.",
  ],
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
