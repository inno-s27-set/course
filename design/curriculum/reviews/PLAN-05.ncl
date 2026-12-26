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
let access = [auth, c.verify-access-rule, c.diagnose-discrepancy, c.prevent-credential-disclosure] in
let tools = [t.browser-devtools.id, t.openobserve.id, t.python-debugger.id, t.pytest.id, c.trace-behavior] in
let opening = [c.trace-behavior, c.localize-reachability-failure, c.verify-deployment, c.recover-service] in
let security = "design/plans/security.md" in
let project = point "software-project" "2026 customer access" & { timing = "unknown" } in
{
  # Draft exercises have sections but no scheduled activity or operation IDs.
  operations = [],
  readings = [],
  entry = [],
  diagnostics = [],
  assumptions = [
    {
      item = c.trace-behavior,
      source = plan ++ " · requires, limit",
      scope = "Staging precedes this investigation. Prior request tracing does not establish session or ownership knowledge.",
    }
  ],
  intrinsic = [
    {
      item = c.verify-access-rule,
      requires = [
        {
          item = auth,
          performance = "apply",
          source = "design/competencies/cmp/verify-access-rule.md#L12-L18",
          reason = "Choosing permitted and restricted controls requires applying the action and resource rule to each actor.",
        }
      ],
    }
  ],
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
  reviews = [
    review
      start
      "assessment/quizzes/quiz/QUIZ-05.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Opening quiz"
      "Four Week 4 demands and one Week 3 prediction. Earlier three-request practice differs from diagnosis with two probes.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-05.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Quiz items"
      "Blueprint only. Actual evidence and alternatives unavailable.",
    review
      end
      (lecture ++ " · focus")
      "authored"
      "unavailable"
      tools
      "Lecture"
      "No walkthrough, code trace or slides beyond the session focus.",
    review
      end
      "design/plans/browser.md#L3-L4"
      "authored"
      "partial"
      tools
      "Browser reading"
      "No completion deadline. The results-page example does not establish prior ownership practice.",
    review
      end
      "wiki/browser.md#L20-L30"
      "authored"
      "partial"
      tools
      "Network panel"
      "Demonstrates isolating one exchange and checking fresh state. Requires identifying method, URL and payload.",
    review
      end
      "wiki/examples/wrong-temperature.md#L9-L22"
      "authored"
      "partial"
      [c.trace-behavior]
      "Event correlation"
      "Same-second requests require ID matching. No scheduled completion.",
    review
      end
      (security ++ "#L3-L4")
      "authored"
      "partial"
      access
      "Security reading"
      "Linked without a deadline. No prior teaching credit.",
    review
      end
      "wiki/access.md#L3-L46"
      "authored"
      "partial"
      access
      "Ownership and session passage"
      "Explains identity, resource permission and session expiry. Status interpretation requires the API contract.",
    review
      end
      "wiki/examples/wrong-file.md#L3-L16"
      "authored"
      "partial"
      access
      "Download example"
      "Separate signed-in clients and expected file contents matter even when status indicates success.",
    review
      end
      (security ++ "#L8-L34")
      "planned"
      "partial"
      access
      "Worked comparison"
      "Expired session and voter readback extend the draft. No scheduled order or guaranteed rehearsal.",
    review
      end
      "design/plans/plan/PLAN-05/brief.md · EX@LAB-05//EX-01–04"
      "authored"
      "partial"
      (access @ tools)
      "Draft prompts"
      "No activity IDs, API contract, runnable patch, debugger launch or authorization test command. The stack alone cannot establish pytest practice.",
    review
      end
      "design/delivery/full-pilot.md#L56-L58"
      "authored"
      "unavailable"
      (access @ tools)
      "Starter"
      "Running sessions, close action and state lookup missing. Cannot verify the comparison.",
    review
      end
      "labs/lab-05/lab/lab.ncl · software-requirements"
      "planned"
      "partial"
      tools
      "Fixture"
      "Resettable poll, request IDs and events specified. Account provisioning excluded.",
    review
      end
      "design/competencies/README.md#L236-L242"
      "planned"
      "partial"
      [t.python-debugger.id]
      "Formative check"
      "Changed request, breakpoint, value and caller. Timing unspecified. Guided participation cannot certify independent choice.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-06.ncl · checks 1–4"
      "planned"
      "partial"
      access
      "Session 6"
      "Apply ownership, trace session, diagnose denial and select an excessive-access case. Prescribed actors leave case selection uncertain.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-07.ncl · check 5"
      "planned"
      "partial"
      [c.verify-access-rule]
      "Session 7"
      "Ownership application revisited.",
    review
      end
      "assessment/exam.md#L42-L47"
      "planned"
      "partial"
      [t.python-debugger.id]
      "Exam transfer"
      "Candidate caller inspection uses a fresh vote. No fixed ownership item identified.",
    review
      end
      "external/swp_26/Assignment_04.md#L34"
      "planned"
      "partial"
      [c.prevent-credential-disclosure]
      "Software Project"
      "Historical private evidence requirement. No incoming diagnostic.",
  ],
}
