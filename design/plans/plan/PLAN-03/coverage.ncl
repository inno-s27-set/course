let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let layer = r.concepts.container-writable-layer.id in
let volume = r.concepts.named-volume.id in
let restart = r.principles.restart-preserves-writable-layer.id in
let reuse = r.principles.replacement-reuses-mounted-data.id in
let status = { unresolved = "Successful empty lookup versus unavailable storage" } in
let plan = "design/plans/plan/PLAN-03/plan.ncl" in
let lecture = "lectures/lecture-03/session.ncl" in
let ex = fun n => "labs/lab-03/lab/exercises/exercise-0%{n}/exercise.ncl" in
let point = fun loc label => { plan = "PLAN-03", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-03" & { timing = "quiz-start" } in
let end = point "lab" "Week 3 boundary" & { timing = "week-end" } in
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
let storage = [layer, volume, restart, reuse] in
let probes = [t.docker-compose.id, t.curl.id, c.inspect-stored-state, c.recover-service] in
let quiz-items = [c.prepare-change, c.interpret-ci-run, c.verify-deployment, c.run-known-revision] in
{
  assumptions = [claims.patch-application, claims.staging-deployment],
  entry = [],
  diagnostics = [],
  reviews = [
    review
      start
      "assessment/quizzes/quiz/QUIZ-03.ncl · checks 1–5"
      "planned"
      "partial"
      quiz-items
      "Opening quiz"
      "Four Week 2 demands and Week 1 revision recall. Earlier prescribed link checks leave independent selection uncertain.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-03.md · Draft coverage"
      "authored"
      "unavailable"
      quiz-items
      "Quiz items"
      "Coverage table only. Actual questions and alternatives unavailable.",
    review
      end
      (lecture ++ " · isolate through predict-source")
      "authored"
      "partial"
      storage
      "Lecture"
      "Schedule describes a timeline, diagrams and transcripts. Separate presentation materials unavailable.",
    review
      end
      "design/delivery/verify-release.md#L180-L181"
      "authored"
      "partial"
      storage
      "Reading"
      "Student reading identified without a completion point. No earlier teaching credit.",
    review
      end
      "wiki/containers/storage.md#L5-L70"
      "authored"
      "partial"
      storage
      "Storage passage"
      "Explains layers, volume reuse and bind mounts. Examples require comparing paths and IDs.",
    review
      end
      "wiki/examples/data-loss-after-redeployment.md#L8-L32"
      "authored"
      "partial"
      storage
      "Worked investigation"
      "Greenhouse example compares sources at one destination and introduces a two-part lookup key. No scheduled deadline.",
    review
      end
      "design/delivery/verify-release.md#check-what-survives-container-replacement"
      "planned"
      "partial"
      storage
      "Transfer"
      "The changed host directory asks about a bind mount. Named-volume practice alone cannot establish familiarity with host paths.",
    review
      end
      "labs/lab-03/lab/lab.ncl · software-requirements"
      "authored"
      "unavailable"
      (probes @ storage)
      "Pilot implementation"
      "No runnable fixture, patch or keyed lookup in the lab. Exit codes, failure control and replacement command remain open.",
    review
      end
      (ex "1" ++ " · Draft exercise")
      "authored"
      "partial"
      probes
      "Lab prompts"
      "Project listing command present. Draft checks across four exercises do not establish executable probe behavior.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-04.ncl · checks 1–4"
      "planned"
      "partial"
      probes
      "Session 4"
      "Survival, query selection, mount diagnosis and safe recovery. Running a supplied lookup leaves independent query selection uncertain.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-05.ncl · check 5"
      "planned"
      "partial"
      [c.recover-service]
      "Session 5"
      "Replacement prediction revisited.",
    review
      end
      "assessment/exam.md#L30"
      "planned"
      "partial"
      [c.diagnose-discrepancy]
      "Candidate exam transfer"
      "Distinguish a staging path issue from a connection change. No confirmed container-specific item.",
    review
      end
      "external/swp_26/Assignment_05.md#L122-L124"
      "planned"
      "partial"
      [c.communicate-evidence]
      "Software Project"
      "Historical configuration documentation requirement. No Docker mandate or incoming proficiency established.",
  ],
}
