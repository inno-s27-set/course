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
let trial = "external/swp_26/Assignment_06.md" in
let comparison = point "lab" "First request comparison" & { exercise = "EX-02", timing = "unknown" } in
{
  # Draft exercises have no scheduled operations. Prose alone cannot order them.
  operations = [],
  readings = [],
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
}
