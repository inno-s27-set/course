let r = import "../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-06/plan.ncl" in
let lecture = "lectures/lecture-06/session.ncl" in
let ex = fun n => "labs/lab-06/lab/exercises/exercise-0%{n}/exercise.ncl" in
let point = fun loc label => { plan = "PLAN-06", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-06" & { timing = "quiz-start" } in
let end = point "lab" "Week 6 boundary" & { timing = "week-end" } in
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
    "assessment/quizzes/quiz/QUIZ-06.ncl · check %{n}"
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
let caller = { unresolved = "Caller frames and argument passing" } in
let decision = { unresolved = "Trace the value that selects a branch" } in
let status = { unresolved = "Interpret vote response status against the API contract" } in
let reset = { unresolved = "Restore equivalent poll and voter state between trials" } in
let boundary = { unresolved = "Separate an HTTP handler from a service rule" } in
let project = point "software-project" "2026 assignments" & { timing = "unknown" } in
{
  # No scheduled activity IDs in the four drafts.
  operations = [],
  readings = [],
  events = [
    quiz "1" c.verify-access-rule "apply" "Apply ownership to a request",
    quiz "2" c.trace-behavior "apply" "Trace the session through the request",
    quiz "3" c.diagnose-discrepancy "apply" "Distinguish missing authentication from denied ownership",
    quiz "4" c.verify-access-rule "apply" "Select a case exposing excessive access",
    quiz "5" c.trace-behavior "apply" "Trace a browser request to the service",
    event
      (point "lecture" "Inline comparison")
      (lecture ++ " · focus")
      caller
      "assume"
      "explain"
      "unknown"
      "Account for the extra call"
      "Tracing the separated rule requires following arguments across functions.",
    event
      (point "lecture" "Inline comparison")
      (lecture ++ " · focus")
      boundary
      "practise"
      "explain"
      "unknown"
      "Compare isolation and tracing cost"
      "Focus only. No demonstration sequence.",
    practice "1" t.python-debugger.id "practise" "procedure" "unknown" "Start the API under the local debugger" "No launch command.",
    practice "1" t.openobserve.id "practise" "procedure" "unknown" "Locate matching staging logs" "Viewer named in lab stack. No filter provided.",
    practice "1" c.inspect-stored-state "check" "procedure" "unknown" "Record the initial poll and choice" "Existing vote required. Read method unspecified.",
    practice "2" c.locate-code "practise" "apply" "unknown" "Match the switch to its HTTP handler" "Faulty revision and matching staging fixture specified.",
    practice "2" caller "assume" "apply" "unknown" "Inspect the caller and service input" "Local pause requested without a frame walkthrough.",
    practice "2" c.trace-behavior "practise" "apply" "unknown" "Compare the local branch with the staging event" "Equivalent switch in separate environments.",
    practice "2" decision "check" "explain" "unknown" "Identify the branch-selecting value" "Open poll with Ana switching from A to B.",
    practice "2" status "check" "apply" "unknown" "Compare returned status with the contract" "No status code specified in the draft.",
    practice "3" reset "assume" "procedure" "unknown" "Restore the seed after capturing the failure" "Keep the open poll and original choice fixed.",
    practice "3" c.prepare-change "practise" "apply" "unknown" "Patch the service branch" "Patch contents and amount of guidance unavailable.",
    practice
      "3"
      { unresolved = "Invoke unit and regression checks" }
      "practise"
      "procedure"
      "unknown"
      "Run both checks"
      "No test invocation or assertions supplied.",
    practice "3" c.inspect-stored-state "check" "apply" "unknown" "Compare stored choice and response before and after repair" "A status alone cannot establish persistence.",
    practice "3" caller "check" "explain" "unknown" "Explain the second request’s caller and input" "Second request parameters unspecified.",
    practice "4" decision "assume" "apply" "unknown" "Change the closed-poll decision" "Introduce a small defect in a reset local copy.",
    practice "4" t.python-debugger.id "practise" "apply" "independent" "Choose a breakpoint" "Student selects the stop for the supplied closed-poll switch.",
    practice "4" caller "practise" "apply" "unknown" "Inspect caller and open flag" "Revert, reset and repeat.",
    practice "4" r.concepts.test-oracle.id "check" "apply" "unknown" "Verify rejection and unchanged vote" "Compare both responses and stored choices from the same closed state.",
    event
      end
      (plan ++ " · check")
      t.python-debugger.id
      "check"
      "apply"
      "unknown"
      "Pause a second request and show input and caller"
      "Live observation required. Passing tests cannot demonstrate debugger use.",
    event
      end
      (plan ++ " · check")
      decision
      "check"
      "explain"
      "unknown"
      "Identify the branch-selecting value"
      "Second request. No guarantee of independent probe choice.",
    event
      project
      "external/swp_26/Assignment_05.md#L189-L199"
      c.trace-behavior
      "practise"
      "explain"
      "unknown"
      "Explain a multi-component request and its boundaries"
      "SWP requires a sequence diagram. Week 6 traces supplied code only.",
    event
      project
      "external/swp_26/Assignment_06.md#L212-L220"
      c.judge-compliance
      "practise"
      "apply"
      "unknown"
      "Verify maintenance acceptance criteria before merge"
      "Keep affected tests current. Running supplied checks samples only part of this work.",
  ],
}
