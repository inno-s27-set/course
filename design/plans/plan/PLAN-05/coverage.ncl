let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-05/plan.ncl" in
let lecture = "lectures/lecture-05/session.ncl" in
let point = fun loc label => { plan = "PLAN-05", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-05" & { timing = "quiz-start" } in
let end = point "lab" "Week 5 boundary" & { timing = "week-end" } in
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
let access = [auth, c.verify-access-rule, c.diagnose-discrepancy, c.prevent-credential-disclosure] in
let tools = [t.browser-devtools.id, t.openobserve.id, t.python-debugger.id, t.pytest.id, c.trace-behavior] in
let opening = [c.trace-behavior, c.localize-reachability-failure, c.verify-deployment, c.recover-service] in
let security = "design/plans/security.md" in
{
  assumptions = [claims.trace-access],
  entry = [],
  diagnostics = [],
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
