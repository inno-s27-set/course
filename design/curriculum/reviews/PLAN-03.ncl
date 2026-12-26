let r = import "../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let layer = r.concepts.container-writable-layer.id in
let volume = r.concepts.named-volume.id in
let restart = r.principles.restart-preserves-writable-layer.id in
let reuse = r.principles.replacement-reuses-mounted-data.id in
let identity = { unresolved = "Container identity versus process uptime" } in
let mount = { unresolved = "Mount source, destination and write path" } in
let status = { unresolved = "Successful empty lookup versus unavailable storage" } in
let key = { unresolved = "Keep poll and voter fixed across lookup probes" } in
let plan = "design/plans/plan/PLAN-03/plan.ncl" in
let lecture = "lectures/lecture-03/session.ncl" in
let ex = fun n => "labs/lab-03/lab/exercises/exercise-0%{n}/exercise.ncl" in
let point = fun loc label => { plan = "PLAN-03", location = loc, anchor = label } in
let talk = fun name slug => point "lecture" name & { activity = name, operation = "OP@PLAN-03//ACT:%{name}//%{slug}" } in
let step = fun n name slug => point "lab" name & { exercise = "EX-0%{n}", activity = name, operation = slug } in
let start = point "quiz" "QUIZ-03" & { timing = "quiz-start" } in
let end = point "lab" "Week 3 boundary" & { timing = "week-end" } in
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
    "assessment/quizzes/quiz/QUIZ-03.ncl · check %{n}"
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
let storage = [layer, volume, restart, reuse] in
let probes = [t.docker-compose.id, t.curl.id, c.inspect-stored-state, c.recover-service] in
let quiz-items = [c.prepare-change, c.interpret-ci-run, c.verify-deployment, c.run-known-revision] in
{
  entry = [],
  diagnostics = [],
  assumptions = [
    { item = c.prepare-change, source = plan ++ " · background", scope = "Prior patch application, without evidence of independent patch design." },
    { item = c.verify-deployment, source = plan ++ " · background, requires", scope = "Previous staging deployment expected. No individual diagnostic supplied." },
  ],
  readings = [],
  intrinsic = [
    {
      item = restart,
      requires = [
        need
          "wiki/containers/storage.md#restart-preserves-writable-layer"
          layer
          "explain"
          "The restart guarantee concerns writes in the retained container layer.",
      ]
    },
    {
      item = reuse,
      requires = [
        need
          "wiki/containers/storage.md#replacement-reuses-mounted-data"
          mount
          "explain"
          "A repeated destination alone cannot identify the retained source. A named volume and a host directory are alternatives.",
      ]
    },
  ],
  operations = [
    op
      (talk "isolate" "mark-stalled-service")
      "guided"
      "Staff mark service start times on the supplied timeline."
      [
        need (lecture ++ " · isolate.results") identity "recognize" "A stable ID alone cannot exclude a restart.",
      ],
    op
      (talk "layers" "trace-writes")
      "guided"
      "Labelled diagram with two writes."
      [
        need
          (lecture ++ " · layers.task")
          { unresolved = "Directory path containment" }
          "apply"
          "Determine whether each write is inside the mounted directory.",
      ],
    op
      (talk "predict-storage" "mark-surviving-records")
      "guided"
      "Two paths, one volume and a replacement."
      [
        need (lecture ++ " · predict-storage.results") reuse "apply" "Predict the mounted write separately from the discarded layer.",
      ],
    op
      (step "1" "baseline" "start-inspect-lookup")
      "guided"
      "Seeded project, uptime probe and keyed lookup promised."
      [
        need (ex "1" ++ " · Draft exercise") t.terminal-and-shell.id "procedure" "Run the supplied docker compose ps command.",
        need (ex "1" ++ " · baseline.task") key "recognize" "Establish Ada’s A in poll 31 as the baseline.",
      ],
    op
      (step "2" "recover" "restart-hung-app")
      "guided"
      "Project listing and logs supplied. Students choose the service."
      [
        need
          (ex "2" ++ " · recover.decisions")
          { unresolved = "Map service logs to the stalled component" }
          "apply"
          "Target only the application because the timeout alone does not locate the failure.",
      ],
    op
      (step "2" "recover" "retry-and-verify")
      "guided"
      "Compare the retry with the initial probes."
      [
        need (ex "2" ++ " · recover.operations retry-and-verify") identity "apply" "Exclude a database restart using both ID and uptime.",
      ],
    op
      (step "3" "compare" "replace-postgresql")
      "guided"
      "Replacement command supplied after evidence capture."
      [
        need (ex "3" ++ " · compare.operations replace-postgresql") key "procedure" "Repeat the same lookup after readiness to isolate the effect of replacement.",
      ],
    op
      (step "3" "compare" "run-unavailable-control")
      "guided"
      "Unavailable-storage control for the same key."
      [
        need (ex "3" ++ " · compare.operations run-unavailable-control") status "apply" "A failed query cannot establish absence.",
      ],
    op
      (step "3" "compare" "compare-mount")
      "guided"
      "Compare the mount and data directory."
      [
        need (ex "3" ++ " · compare.operations compare-mount") mount "apply" "Explain why a mount at /backup misses writes under /data.",
      ],
    op
      (step "4" "repair" "apply-mount-patch")
      "unknown"
      "Patch supplied, prior application assumed."
      [
        need (ex "4" ++ " · repair.operations apply-mount-patch") t.git.id "procedure" "Apply and inspect the mount diff.",
      ],
    op
      (step "4" "repair" "deploy-patch")
      "unknown"
      "Staging procedure provided."
      [
        need (ex "4" ++ " · repair.operations deploy-patch") c.verify-deployment "apply" "Verify the serving revision before attributing persistence to the patch.",
      ],
    op
      (step "4" "repair" "save-and-replace-in-staging")
      "guided"
      "Repeat the source changes on staging with a fresh vote."
      [
        need (ex "4" ++ " · repair.operations save-and-replace-in-staging") key "apply" "Use poll 32 consistently on staging rather than comparing against the local poll 31 fixture.",
      ],
    op
      (step "4" "repair" "explain-retained-state")
      "guided"
      "Explain automatic cleanup only."
      [
        need
          (ex "4" ++ " · repair.operations explain-retained-state")
          { unresolved = "Lab-specific resource retention policy" }
          "explain"
          "Volume persistence alone cannot predict what the deployment script removes.",
      ],
  ],
  events = [
    quiz "1" c.prepare-change "apply" "Select the smallest reviewable diff",
    quiz "2" c.interpret-ci-run "recognize" "Identify the tested revision",
    quiz "3" c.verify-deployment "apply" "Compare deployed and merged revisions",
    quiz "4" c.verify-deployment "apply" "Select a check covering both deployed links",
    quiz "5" c.run-known-revision "recognize" "Identify the requested revision in a checkout log",
    event
      (talk "layers" "trace-writes")
      (lecture ++ " · layers.task")
      mount
      "demonstrate"
      "apply"
      "guided"
      "Trace writes on either side of a mount"
      "Labelled paths and destinations.",
    event
      (talk "predict-source" "compare-lookups")
      (lecture ++ " · predict-source.task")
      status
      "practise"
      "apply"
      "guided"
      "Separate an empty result from service failure"
      "Printed lookup outcomes.",
    event
      (step "4" "repair" "save-locally-and-replace")
      (ex "4" ++ " · repair.operations save-locally-and-replace")
      mount
      "practise"
      "apply"
      "guided"
      "Compare original and empty volumes"
      "Reattach the original and check each replacement.",
    event
      (step "1" "baseline" "start-inspect-lookup")
      (ex "1" ++ " · Draft exercise")
      t.docker-compose.id
      "practise"
      "procedure"
      "guided"
      "Identify application and database services"
      "docker compose ps supplied."
    & { evidence | force = "authored" },
    prompt "1" "baseline" c.inspect-stored-state "Confirm the initial vote" "Record service IDs and database uptime.",
    prompt "2" "recover" identity "Rule out a database restart" "Show the retry, original vote and uptime.",
    prompt "3" "compare" status "Distinguish failed and empty queries" "Compare IDs, lookups and the write path.",
    prompt "4" "repair" mount "Show volume identity and vote after each change" "Also explain cleanup.",
    event
      (point "lab" "Retry evidence" & { check = "CHECK@LAB-03//EX-02//recovery-demo", exercise = "EX-02" })
      (ex "2" ++ " · recovery-demo.evidence")
      identity
      "check"
      "apply"
      "guided"
      "Establish database continuity"
      "Supplied probes. A successful retry alone is insufficient.",
    event
      (point "lab" "Changed source" & { check = "CHECK@LAB-03//EX-04//mount-demo", exercise = "EX-04" })
      (ex "4" ++ " · mount-demo.evidence, limit")
      mount
      "check"
      "changed-case"
      "guided"
      "Predict visibility with another empty volume at /data"
      "Prediction before hints. Supplied inspection command leaves probe choice untested.",
    event
      (point "software-project" "Development process" & { timing = "unknown" })
      "external/swp_26/Artifact_Requirements.md#L574"
      c.communicate-evidence
      "practise"
      "explain"
      "unknown"
      "Document reproducible development setup"
      "Containers are one option. The lab can supply evidence about required mounts.",
  ],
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
      "design/plans/containers.md#L3-L4"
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
      "design/plans/containers.md#worked-example"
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
