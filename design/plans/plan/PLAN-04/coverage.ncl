let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-04/plan.ncl" in
let lecture = "lectures/lecture-04/session.ncl" in
let ex = fun n => "labs/lab-04/lab/exercises/exercise-0%{n}/exercise.ncl" in
let point = fun loc label => { plan = "PLAN-04", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-04" & { timing = "quiz-start" } in
let end = point "lab" "Week 4 boundary" & { timing = "week-end" } in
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
let loop = r.concepts.loopback-address.id in
let port = r.concepts.published-port.id in
let rule = r.principles.loopback-only-publication.id in
let network = [loop, port, rule, c.localize-reachability-failure, c.trace-behavior] in
let tools = [t.ssh.id, t.curl.id, t.openobserve.id, t.docker-compose.id, c.verify-deployment] in
let opening = [c.recover-service, c.inspect-stored-state, c.diagnose-discrepancy, c.prepare-change] in
{
  assumptions = [claims.staging-patch, claims.inspect-container],
  entry = [],
  diagnostics = [],
  reviews = [
    review
      start
      "assessment/quizzes/quiz/QUIZ-04.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Opening quiz"
      "Four Week 3 storage demands and one Week 2 diff decision. Supplied probes leave independent query selection uncertain.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-04.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Quiz evidence"
      "Blueprint only. No question stimuli or alternatives to inspect.",
    review
      end
      (lecture ++ " · problem, focus, introduce")
      "authored"
      "partial"
      network
      "Lecture"
      "Scenario and intended coverage available. No slide sequence or worked lecture transcript.",
    review
      end
      "design/delivery/verify-release.md#L214-L215"
      "authored"
      "partial"
      network
      "Reading"
      "Student reading and example linked without a completion point. No prior teaching credit.",
    review
      end
      "wiki/networking.md#L46-L78"
      "authored"
      "partial"
      network
      "Proxy and tunnel passages"
      "Following the upstream requires URL components. Local forwarding requires distinguishing both loopback endpoints.",
    review
      end
      "wiki/examples/unreachable-forecast.md#L7-L29"
      "authored"
      "partial"
      network
      "Worked investigation"
      "Connection trace identifies a laptop proxy while the VM reaches its assigned IP. No guaranteed preparation before route-demo.",
    review
      end
      "design/delivery/verify-release.md#L231-L260"
      "planned"
      "partial"
      network
      "Three-request comparison"
      "Worked example includes the laptop-only variant. Timing relative to the practical check is unclear.",
    review
      end
      "design/delivery/verify-release.md#L265-L268"
      "planned"
      "partial"
      network
      "Other proposals"
      "Moving the client into a container and diagnosing port conflicts are proposed checks without scheduled prompts.",
    review
      end
      (ex "2" ++ " · capabilities.requests")
      "authored"
      "partial"
      tools
      "Draft commands"
      "Drafts specify probes and evidence. Host-labelled curl, deployment and build commands are promised without runnable lab invocations.",
    review
      end
      "labs/lab-04/lab/lab.ncl · software-requirements"
      "authored"
      "unavailable"
      (network @ tools)
      "Starter and rehearsal"
      "No running API, application events, embedded build ID or binding patch to inspect. VM smoke checks cannot verify laptop access.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-05.ncl · checks 1–4"
      "planned"
      "partial"
      (network @ [c.verify-deployment])
      "Session 5"
      "Trace the request, locate failure from two probes, match the build and distinguish binding from routing.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-06.ncl · check 5"
      "planned"
      "partial"
      [c.trace-behavior]
      "Session 6"
      "Browser-to-service tracing recurs.",
    review
      end
      "assessment/exam.md#L42-L46"
      "planned"
      "partial"
      [c.trace-behavior]
      "Defense transfer"
      "Changed evidence requires matching the poll and request before tracing rendering. No fixed staging diagnosis established.",
    review
      end
      "external/swp_26/Assignment_04.md#L233-L244"
      "planned"
      "partial"
      [c.verify-deployment]
      "Release verification"
      "Historical expectation only. No incoming proficiency or mandated network configuration inferred.",
  ],
}
