let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let t = r.tools in
let c = std.record.map (fun _ value => value.id) r.competencies in
let point = fun loc label => { plan = "PLAN-02", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-02" & { timing = "quiz-start" } in
let end = point "lab" "Week 2 boundary" & { timing = "week-end" } in
let collab = "design/delivery/collaboration.md" in
let assessment = "design/assessment/assessment.md" in
let boundary = fun where src kind extent targets topic note =>
  {
    through = where,
    source = src,
    evidence = kind,
    status = extent,
    items = targets,
    scope = topic,
    limits = note
  }
in
let opening = [c.run-known-revision, c.explain-transformation, c.prepare-change] in
let workflow = [t.git.id, t.github.id, t.github-actions.id, c.interpret-ci-run, c.verify-deployment] in
{
  assumptions = [claims.local-startup],
  entry = [],
  diagnostics = [],
  reviews = [
    boundary
      start
      (assessment ++ "#L166-L178")
      "planned"
      "partial"
      opening
      "Opening quiz"
      "Week 1 only. Guided checkout and a supplied patch leave command, evidence and file selection practice uncertain. Week 2 teaching comes later.",
    boundary
      start
      "assessment/quizzes/quiz/QUIZ-02.ncl · checks 1–5"
      "authored"
      "unavailable"
      opening
      "Question evidence"
      "Blueprint only. Actual stimuli, distractors and changed-case demands unavailable.",
    boundary
      end
      "lectures/lecture-02/session.ncl · focus"
      "authored"
      "unavailable"
      workflow
      "Lecture and reading"
      "No worked lecture or assigned passage with a deadline identified. No teaching credit for wiki availability.",
    boundary
      end
      "labs/lab-02/README.md · exercises 1–4"
      "authored"
      "partial"
      (opening @ workflow)
      "Lab prompts"
      "Draft prompts and evidence checks only. Timing within activities is unresolved.",
    boundary
      end
      "labs/lab-02/lab/lab.ncl · software-requirements"
      "authored"
      "unavailable"
      (workflow @ [t.lab-script.id, t.python-interpreter.id, t.ssh.id])
      "Starter, commands and checks"
      "No application, branch history, tally test, CI workflow, deployment script or running build to inspect. Integration commands are proposals.",
    boundary
      end
      "assessment/quizzes/quiz/QUIZ-03.ncl · checks 1–4"
      "planned"
      "partial"
      [c.prepare-change, c.interpret-ci-run, c.verify-deployment]
      "Session 3 transfer"
      "Diff selection, tested revision, build comparison and two-link check selection. Following prescribed links leaves independent check selection uncertain.",
    boundary
      end
      "assessment/quizzes/quiz/QUIZ-04.ncl · check 5"
      "planned"
      "partial"
      [c.prepare-change]
      "Session 4 recall"
      "Smallest reviewable diff revisited. No Week 2 quiz credit.",
    boundary
      end
      "design/assessment/exam.md#L32-L47"
      "planned"
      "partial"
      [c.evaluate-repairs, c.run-known-revision]
      "Exam transfer"
      "Compare patches from a common state and submit a retrievable revision. No fixed merged-link case identified in assessment/exam.md · candidate cases.",
    boundary
      end
      (collab ++ "#L47-L56")
      "planned"
      "partial"
      [t.github.id]
      "Participation"
      "Blocked-merge quiz proposed without a session. SWP expectations are historical and supply no entry diagnostic.",
  ],
}
