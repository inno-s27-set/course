let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let t = r.tools in
let c = std.record.map (fun _ value => value.id) r.competencies in
let latest = r.principles.latest-accepted-update.id in
let state = r.concepts.current-state-and-event-history.id in
let moving = r.principles.moving-preserves-total.id in
let point = fun _location _anchor => { plan = "PLAN-01", location = _location, anchor = _anchor } in
let end = point "lab" "Week 1 boundary" & { timing = "week-end" } in
let setup = "design/delivery/lab-lifecycle.md#L35-L44" in
let boundary = fun _location _source _evidence _status _items _limits =>
  {
    through = end,
    scope = _location,
    source = _source,
    evidence = _evidence,
    status = _status,
    items = _items,
    limits = _limits
  }
in
let tally = [latest, state, moving, c.explain-transformation, r.concepts.test-oracle.id] in
let tools = [
  t.terminal-and-shell.id,
  t.nix.id,
  t.git.id,
  t.github.id,
  t.docker.id,
  t.python-interpreter.id,
  c.run-known-revision,
  c.prepare-change
]
in
{
  assumptions = [claims.prior-programming],
  entry = [],
  diagnostics = [],
  reviews = [
    boundary
      "Lecture and reading"
      "lectures/lecture-01/session.ncl · focus"
      "authored"
      "unavailable"
      (tally @ tools)
      "Only a focus statement. No walkthrough or assigned passage with a completion deadline. The proposed platform checklist does not establish reading completion.",
    boundary
      "Lab prompts"
      "labs/lab-01/README.md · exercises 1–3"
      "authored"
      "partial"
      (tools @ tally @ [c.communicate-evidence])
      "Draft instructions and evidence prompts exist. No operation IDs establish within-exercise order.",
    boundary
      "Starter and commands"
      "design/plans/plan/PLAN-01/brief.md · EX@LAB-01//EX-01–03"
      "authored"
      "unavailable"
      (tools @ tally)
      "No implementation, platform commands, counter, smoke assertions, readiness script or review patch to inspect.",
    boundary
      "Individual setup"
      setup
      "planned"
      "partial"
      tools
      "Proposed tool lookup and shell versus daemon diagnosis. No scheduled changed-case check or proof of individual success from a partner run.",
    boundary
      "Opening quiz"
      "design/assessment/assessment.md#L168-L177"
      "planned"
      "complete"
      []
      "No quiz in session 1. Quiz 1 opens session 2.",
    boundary
      "Later quiz demands"
      "assessment/quizzes/quiz/QUIZ-02.ncl · checks 1–5"
      "planned"
      "partial"
      [c.run-known-revision, c.explain-transformation, c.prepare-change]
      "Revision recognition, checkout command selection, clean-run evidence, input prediction and file selection. Guided checkout and a fixed patch leave selection practice uncertain. Blueprint only.",
    boundary
      "Later revision recall"
      "assessment/quizzes/quiz/QUIZ-03.ncl · check 5"
      "planned"
      "partial"
      [c.run-known-revision]
      "Session 3 revisits log recognition. Neither later quiz is a Week 1 event.",
    boundary
      "Exam transfer"
      "assessment/exam.md#L42"
      "authored"
      "partial"
      [c.explain-transformation]
      "Defense requires prediction on changed input before execution. Repeating the same switch does not demonstrate transfer. No fixed Week 1 setup item identified.",
    boundary
      "Project transfer"
      "design/curriculum/swp-evidence.md · Weeks 2–3"
      "planned"
      "partial"
      [c.run-known-revision, t.github.id]
      "Historical expectations only. No incoming diagnostic or confirmed 2027 requirement.",
  ],
}
