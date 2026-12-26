let r = import "../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-04/plan.ncl" in
let lecture = "lectures/lecture-04/session.ncl" in
let ex = fun n => "labs/lab-04/lab/exercises/exercise-0%{n}/exercise.ncl" in
let point = fun loc label => { plan = "PLAN-04", location = loc, anchor = label } in
let step = fun n name slug => point "lab" name & { exercise = "EX-0%{n}", activity = name, operation = slug } in
let start = point "quiz" "QUIZ-04" & { timing = "quiz-start" } in
let end = point "lab" "Week 4 boundary" & { timing = "week-end" } in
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
    "assessment/quizzes/quiz/QUIZ-04.ncl · check %{n}"
    target
    "check"
    level
    "independent"
    task
    "Printed choices under design/assessment/assessment.md#L166-L178. No tool execution."
in
let prompt = fun n name target task help =>
  event
    (point "lab" "Evidence check" & { exercise = "EX-0%{n}", activity = name })
    (ex n ++ " · Evidence check")
    target
    "check"
    "apply"
    "unknown"
    task
    help
  & { evidence | force = "authored" }
in
let need = fun src target level why =>
  { source = src, item = target, performance = level, reason = why }
in
let op = fun pos aid help edges =>
  { at = pos, evidence = "planned", guidance = aid, support = help, requires = edges }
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
let loop = r.concepts.loopback-address.id in
let port = r.concepts.published-port.id in
let rule = r.principles.loopback-only-publication.id in
let route = { unresolved = "Reverse proxy route to an upstream service" } in
let tunnel = { unresolved = "SSH local forwarding endpoints" } in
let response = { unresolved = "Connection failure versus HTTP response" } in
let match-event = { unresolved = "Correlate a request with a fresh application event" } in
let build = { unresolved = "Checkout versus embedded build identity" } in
let network = [loop, port, rule, c.localize-reachability-failure, c.trace-behavior] in
let tools = [t.ssh.id, t.curl.id, t.openobserve.id, t.docker-compose.id, c.verify-deployment] in
let opening = [c.recover-service, c.inspect-stored-state, c.diagnose-discrepancy, c.prepare-change] in
let guide = "design/plans/networking.md" in
let probe = step "2" "probe" in
let retest = step "3" "retest" in
{
  entry = [],
  diagnostics = [],
  assumptions = [
    { item = c.verify-deployment, source = plan ++ " · background", scope = "Prior staging use and patch application expected. No individual verification supplied." },
    { item = t.docker-compose.id, source = ex "2" ++ " · Assume", scope = "Inspect a running container before interpreting its publication." },
  ],
  readings = [],
  intrinsic = [
    {
      item = rule,
      requires = [
        need
          "wiki/networking.md#loopback-only-publication"
          loop
          "explain"
          "Whether the destination is local depends on where the client runs.",
        need
          "wiki/networking.md#loopback-only-publication"
          port
          "explain"
          "The host address of the publication determines which direct requests can use it.",
      ],
    }
  ],
  operations = [
    op
      (step "1" "verify-build" "connect-and-compare-checkout")
      "guided"
      "Host, commit and SSH commands supplied."
      [
        need (ex "1" ++ " · verify-build.operations connect-and-compare-checkout") t.terminal-and-shell.id "procedure" "Execute the checkout check on the assigned VM.",
      ],
    op
      (step "1" "verify-build" "build-deploy-and-probe")
      "guided"
      "Supplied identity probe runs on the VM."
      [
        need (ex "1" ++ " · verify-build.support") build "explain" "A matching checkout cannot identify the serving process when build metadata is absent.",
      ],
    op
      (probe "check-viewer-binding")
      "guided"
      "Prepared filtered viewer and tunnel."
      [
        need (ex "2" ++ " · probe.operations check-viewer-binding") tunnel "procedure" "Reach the private viewer through SSH without forwarding the application test.",
      ],
    op
      (probe "request-loopback")
      "guided"
      "Host-labelled command and known poll ID."
      [
        need (ex "2" ++ " · capabilities.response") r.concepts.test-oracle.id "apply" "Check the poll ID because a default proxy response can also succeed.",
      ],
    op
      (probe "match-control-event")
      "guided"
      "Filtered stream and successful control."
      [
        need (ex "2" ++ " · capabilities.events") match-event "apply" "Compare time, path and status before using missing events as evidence.",
      ],
    op
      (probe "predict-and-try-assigned-ip")
      "guided"
      "Direct requests with method, path and port fixed."
      [
        need (ex "2" ++ " · capabilities.requests") response "recognize" "Record a failed connection separately from an HTTP error.",
        need (ex "2" ++ " · probe.operations predict-and-try-assigned-ip") rule "apply" "Predict access to the assigned IP from both clients.",
      ],
    op
      (probe "inspect-publication-route")
      "unknown"
      "Inspection assumed. The diagram is supplied."
      [
        need (ex "2" ++ " · capabilities.binding") port "apply" "Read the running host binding on port 8080.",
        need (ex "2" ++ " · probe.operations inspect-publication-route") route "explain" "Separate Caddy forwarding from the publication that admits a connection.",
      ],
    op
      (retest "advance-checkout")
      "unknown"
      "Binding patch supplied."
      [
        need (ex "3" ++ " · retest.operations advance-checkout") t.git.id "procedure" "Advance the checkout and inspect the binding diff.",
      ],
    op
      (retest "probe-before-redeploy")
      "guided"
      "Identity probe before redeployment."
      [
        need (ex "3" ++ " · retest.operations probe-before-redeploy") build "apply" "Compare the old serving revision with the updated checkout.",
      ],
    op
      (retest "repeat-requests")
      "guided"
      "Repeat the same three requests individually."
      [
        need (ex "3" ++ " · Draft exercise") loop "apply" "Keep VM loopback distinct from the assigned IP on both clients.",
      ],
    op
      (retest "match-events")
      "guided"
      "One request at a time."
      [
        need (ex "3" ++ " · Evidence check") match-event "apply" "Associate each expected poll response with a distinct fresh event.",
      ],
    op
      (retest "recheck-publication")
      "guided"
      "Refresh the viewer through SSH."
      [
        need (ex "3" ++ " · retest.operations recheck-publication") rule "apply" "Check the viewer binding separately because tunnel access does not establish direct exposure.",
      ],
  ],
  events = [
    quiz "1" c.recover-service "apply" "Predict survival after container replacement",
    quiz "2" c.inspect-stored-state "apply" "Select a query separating missing data from display failure",
    quiz "3" c.diagnose-discrepancy "apply" "Infer the responsible mount",
    quiz "4" c.recover-service "apply" "Select recovery preserving the volume",
    quiz "5" c.prepare-change "apply" "Select the smallest reviewable diff",
    event
      (point "lecture" "Source versus pinned image")
      (lecture ++ " · focus")
      { unresolved = "Pinned image versus local build" }
      "practise"
      "explain"
      "unknown"
      "Compare build time and divergence from CI"
      "Focus statement only.",
    event
      (point "lecture" "Laptop path")
      (lecture ++ " · focus")
      route
      "practise"
      "explain"
      "unknown"
      "Trace the request through Caddy"
      "No ordered lecture activities.",
    event
      (point "lecture" "Destination prediction")
      (lecture ++ " · focus")
      rule
      "practise"
      "apply"
      "unknown"
      "Predict accepted destinations"
      "Order relative to the summary introduction is unknown.",
    event
      (probe "check-viewer-binding")
      (guide ++ "#L66-L76")
      t.ssh.id
      "practise"
      "procedure"
      "guided"
      "Open the private viewer"
      "Proposed ssh -N -L example needs release-specific ports and account.",
    event
      (probe "match-control-event")
      (ex "2" ++ " · probe.support")
      match-event
      "practise"
      "apply"
      "guided"
      "Match a fresh event"
      "Repeat the successful control after checking filters and ingestion delay.",
    prompt "1" "verify-build" build "Identify the first revision mismatch" "Address missing build identity explicitly.",
    prompt "2" "probe" c.localize-reachability-failure "Identify the failed hop" "Record client, address, status and matching event.",
    prompt "3" "retest" match-event "Match a fresh event" "Verify the poll and viewer restriction separately.",
    event
      (point "lab" "Build evidence" & { exercise = "EX-01", check = "CHECK@LAB-04//EX-01//build-demo" })
      (ex "1" ++ " · build-demo.evidence")
      build
      "check"
      "explain"
      "guided"
      "Distinguish checkout and serving revision"
      "Commands supplied. Probe selection untested.",
    event
      (point "lab" "Changed failure" & { exercise = "EX-03", check = "CHECK@LAB-04//EX-03//route-demo" })
      (ex "3" ++ " · route-demo.evidence")
      c.localize-reachability-failure
      "check"
      "changed-case"
      "guided"
      "Choose the next check when only the laptop fails"
      "Diagram and view supplied. VM success at the assigned IP rules out loopback alone.",
    event
      (point "software-project" "Sprint release" & { timing = "unknown" })
      "external/swp_26/Assignment_04.md#L233-L244"
      c.verify-deployment
      "practise"
      "apply"
      "unknown"
      "Make the released increment accessible to the customer and TA"
      "Agreed access method allowed. One laptop check cannot establish continued availability.",
  ],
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
      (guide ++ "#L3-L4")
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
      (guide ++ "#L20-L49")
      "planned"
      "partial"
      network
      "Three-request comparison"
      "Worked example includes the laptop-only variant. Timing relative to the practical check is unclear.",
    review
      end
      (guide ++ "#L54-L64")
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
