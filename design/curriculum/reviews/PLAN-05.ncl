let r = import "../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-05/plan.ncl" in
let lecture = "lectures/lecture-05/session.ncl" in
let ex = fun n => "labs/lab-05/lab/exercises/exercise-0%{n}/exercise.ncl" in
let point = fun loc label => { plan = "PLAN-05", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-05" & { timing = "quiz-start" } in
let end = point "lab" "Week 5 boundary" & { timing = "week-end" } in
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
    "assessment/quizzes/quiz/QUIZ-05.ncl · check %{n}"
    target
    "check"
    level
    "independent"
    task
    "Printed choices under design/assessment/assessment.md#L166-L178. No tool execution."
in
let auth = r.concepts.authorization.id in
let identity = { unresolved = "Authentication and session validity" } in
let contract = { unresolved = "Interpret response status under the supplied API contract" } in
let ids = { unresolved = "Compare signed-in teacher ID with the target poll owner ID" } in
let evidence = { unresolved = "Match response ID to application event" } in
let practice = fun n target action level aid task help =>
  let section = if action == "check" || target == c.prevent-credential-disclosure then "Evidence check" else "Draft exercise" in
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
let project = point "software-project" "2026 customer access" & { timing = "unknown" } in
{
  # Draft exercises have sections but no scheduled activity or operation IDs.
  operations = [],
  readings = [],
  events = [
    quiz "1" c.trace-behavior "apply" "Trace a browser request to the service",
    quiz "2" c.localize-reachability-failure "apply" "Identify the first failed hop from two probes",
    quiz "3" c.verify-deployment "apply" "Match a staging response to its build",
    quiz "4" c.localize-reachability-failure "apply" "Distinguish binding from routing failure",
    quiz "5" c.recover-service "apply" "Predict survival after replacement",
    event
      (point "lecture" "Session lookup")
      (lecture ++ " · focus")
      t.python-debugger.id
      "demonstrate"
      "procedure"
      "guided"
      "Pause, inspect the caller and resume"
      "Planned demonstration in session lookup.",
    event
      (point "lecture" "Revocation comparison")
      (lecture ++ " · focus")
      identity
      "assume"
      "explain"
      "unknown"
      "Distinguish a valid session from a transported credential"
      "Needed to compare server lookup and token expiry.",
    event
      (point "lecture" "Revocation comparison")
      (lecture ++ " · focus")
      { unresolved = "Signed token expiry versus central revocation" }
      "practise"
      "explain"
      "unknown"
      "Compare revocation before expiry"
      "Focus only. No implementation required.",
    practice "1" t.python-debugger.id "practise" "procedure" "unknown" "Launch the local app under the debugger" "No launch command.",
    practice "1" t.browser.id "practise" "procedure" "unknown" "Select the owner and open the poll" "Owner account supplied.",
    practice "1" t.openobserve.id "check" "procedure" "unknown" "Verify local events are visible" "Also confirm voting is open.",
    practice "2" t.python-debugger.id "practise" "procedure" "guided" "Step through session lookup" "Local owner already signed in.",
    practice "2" c.trace-behavior "practise" "apply" "guided" "Trace the session through the request" "Inspect page, request, session presence and status.",
    practice "2" evidence "practise" "apply" "guided" "Match the response to its event" "Use the response ID.",
    practice "2" contract "assume" "explain" "unknown" "Interpret sign-in evidence" "Contract referenced without response examples.",
    practice "2" identity "check" "explain" "unknown" "Establish whether the teacher was signed in" "Use contract and event together.",
    practice "2" c.prevent-credential-disclosure "assume" "apply" "unknown" "Exclude session credentials from notes" "No redaction example in the prompt.",
    practice "3" auth "assume" "apply" "unknown" "Recognize the owner should be allowed to close" "Fresh open poll and faulty revision.",
    practice "3" c.reproduce-discrepancy "practise" "procedure" "unknown" "Reproduce the owner failure through the API" "Owner specified. Request invocation absent.",
    practice "3" c.locate-code "practise" "apply" "unknown" "Locate the ownership comparison" "Fix supplied. Inspection comes first.",
    practice "3" ids "check" "explain" "unknown" "Explain the compared identifiers and response" "No faulty expression supplied in the draft.",
    practice "4" t.python-debugger.id "practise" "apply" "independent" "Choose a breakpoint in the ownership check" "Student chooses the line within the named check.",
    practice "4" ids "practise" "apply" "unknown" "Inspect caller and both IDs before resuming" "Corrected revision and second teacher supplied.",
    practice "4" c.verify-access-rule "practise" "apply" "guided" "Compare teachers on the same open poll" "Non-owner first. Check state before owner closure.",
    practice "4" c.verify-access-rule "check" "apply" "unknown" "Compare responses and resulting states" "Both actors specified. No independent case selection shown.",
    practice "4" { unresolved = "Invoke the supplied authorization tests" } "practise" "procedure" "unknown" "Run the authorization tests" "No runner invocation in the draft.",
    practice "4" identity "check" "explain" "unknown" "Distinguish denial from a missing session" "No expired-session replay specified.",
    event
      end
      (plan ++ " · check")
      c.diagnose-discrepancy
      "check"
      "changed-case"
      "unknown"
      "Distinguish missing authentication from denied ownership"
      "Changed request and API contract. Hint level unspecified.",
    event
      end
      "design/curriculum/weeks.md#L78"
      evidence
      "practise"
      "apply"
      "guided"
      "Match the response to its event"
      "Planned browser and documented API comparison with the same identity.",
    event
      project
      "external/swp_26/Assignment_05.md#L279"
      c.verify-deployment
      "practise"
      "apply"
      "unknown"
      "Provide customer and TA access to the increment"
      "No owner-only poll rule specified.",
    event
      project
      "external/swp_26/Assignment_05.md#L22"
      c.prevent-credential-disclosure
      "assume"
      "apply"
      "unknown"
      "Separate private access details from public evidence"
      "Private submission channel specified.",
  ],
}
