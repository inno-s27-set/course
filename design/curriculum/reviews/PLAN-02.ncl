let r = import "../../registry.ncl" in
let t = r.tools in
let c = std.record.map (fun _ value => value.id) r.competencies in
let revision = { unresolved = "Match revision identifiers across artifacts" } in
let protection = { unresolved = "Protected branch approval rules" } in
let destination = { unresolved = "Match a results link destination to its poll ID" } in
let running = { unresolved = "Distinguish checkout state from the running build" } in
let point = fun loc label => { plan = "PLAN-02", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-02" & { timing = "quiz-start" } in
let end = point "lab" "Week 2 boundary" & { timing = "week-end" } in
let lab = fun n label => point "lab" label & { exercise = "EX-0%{n}", timing = "unknown" } in
let project = point "software-project" "2026 individual contributions" & { timing = "unknown" } in
let plan = "design/plans/plan/PLAN-02/plan.ncl" in
let collab = "design/delivery/collaboration.md" in
let deploy = "design/plans/integration.md" in
let assessment = "design/assessment/assessment.md" in
let swp = "external/swp_26/Assignment_03.md#L105-L110" in
let event = fun where src target action level aid task help =>
  {
    at = where,
    source = src,
    item = target,
    role = action,
    performance = level,
    guidance = aid,
    scope = task,
    support = help,
    evidence = "planned"
  }
in
let quiz = fun n target level task =>
  event
    (start & { anchor | force = "QUIZ-02 check %{n}" })
    "assessment/quizzes/quiz/QUIZ-02.ncl · checks[%{n}] (one-based)"
    target
    "check"
    level
    "independent"
    task
    "Printed alternatives and evidence under design/assessment/assessment.md#L166-L178. No live execution."
in
let draft = fun n target action level task help =>
  let section = if action == "check" then "Evidence check" else "Draft exercise" in
  event
    (lab n section)
    "labs/lab-02/lab/exercises/exercise-0%{n}/exercise.ncl · %{section}"
    target
    action
    level
    "unknown"
    task
    help
  & { evidence | force = "authored" }
in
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
  # The drafts supply no scheduled activity IDs or ordered operations.
  operations = [],
  readings = [],
  entry = [],
  diagnostics = [],
  assumptions = [
    {
      item = c.run-known-revision,
      source = plan ++ " · requires (setup), lab",
      scope = "Week 1 setup precedes local startup. Partner-assisted success does not verify individual readiness or revision selection.",
    }
  ],
  intrinsic = [
    {
      item = c.verify-deployment,
      requires = [
        {
          item = revision,
          performance = "apply",
          source = "design/competencies/cmp/verify-deployment.md#L12-L19",
          reason = "Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct.",
        }
      ],
    }
  ],
  events = [
    quiz "1" c.run-known-revision "recognize" "Identify the requested revision in a checkout log",
    quiz "2" c.run-known-revision "apply" "Select a checkout command for a supplied revision",
    quiz "3" c.explain-transformation "apply" "Predict a supplied input’s result",
    quiz "4" c.prepare-change "apply" "Select files for a focused change",
    quiz "5" c.run-known-revision "apply" "Select evidence of a clean run at the requested revision",
    event
      (point "lecture" "Direct push comparison")
      "lectures/lecture-02/session.ncl · focus"
      protection
      "practise"
      "explain"
      "unknown"
      "Compare review visibility and partner dependence"
      "Same change in both workflows.",
    event
      (point "lecture" "CI evidence")
      "design/curriculum/weeks.md#L75"
      c.interpret-ci-run
      "introduce"
      "explain"
      "unknown"
      "Explain what a CI run establishes"
      "Planned explanation only.",
    event
      (point "lab" "Fresh fork")
      (collab ++ "#L8-L14")
      t.github.id
      "practise"
      "procedure"
      "guided"
      "Grant partner access and require approval on main"
      "Course procedure. The one-time blocked merge demonstration has no fixed week.",
    draft "1" t.git.id "practise" "procedure" "Check out the requested revision" "Revision supplied, command absent.",
    draft "1" c.run-known-revision "practise" "procedure" "Start the local app" "No startup invocation.",
    draft "1" revision "check" "recognize" "Record the checkout revision" "Also record both poll IDs before editing.",
    draft "1" t.browser.id "practise" "procedure" "Locate both results links" "Poll list specified.",
    draft "2" r.principles.latest-accepted-update.id "practise" "apply" "Predict the current choice" "Same switch pattern as Week 1.",
    draft "2" t.python-interpreter.id "practise" "procedure" "Run the tally test" "Test referenced without invocation.",
    draft "2" destination "assume" "apply" "Identify the wrong destination" "Compare both links before tracing history.",
    draft "2" t.git.id "practise" "apply" "Trace a destination through branch history" "Full history promised.",
    draft "2" c.trace-behavior "check" "apply" "Show the change responsible for the destination" "Cite a working revision and the change.",
    draft "3" protection "assume" "recognize" "Inspect protection on main" "Rule configuration absent from draft.",
    draft "3" c.prepare-change "practise" "apply" "Correct the link and inspect the PR diff" "Faulty branch and expected destinations specified. No unrelated edits specified.",
    draft "3" destination "practise" "apply" "Test both destinations locally" "Both expected targets supplied.",
    draft "3" t.github.id "practise" "procedure" "Merge after review" "Inspect diff and CI first.",
    draft "3" revision "assume" "recognize" "Identify the revision attached to the CI run" "The PR alone does not identify what ran.",
    draft "3" c.interpret-ci-run "check" "explain" "Report the tested revision and behavior" "Record both destinations. Workflow contents unavailable.",
    event
      (lab "3" "Author and reviewer")
      (collab ++ "#L47-L56")
      t.github.id
      "check"
      "procedure"
      "unknown"
      "Show partner approval and resulting merge"
      "Inspect metadata for both roles. Review prose is ungraded.",
    event
      (lab "4" "VM login")
      (deploy ++ "#L41-L67")
      t.ssh.id
      "practise"
      "procedure"
      "guided"
      "Connect to staging"
      "Example alias and clone command provided.",
    event
      (lab "4" "Before pull")
      (deploy ++ "#L70-L82")
      t.git.id
      "assume"
      "apply"
      "guided"
      "Verify fork, branch and clean tree"
      "Interpret remote and status output before the supplied fast-forward pull.",
    event
      (lab "4" "Deploy")
      (deploy ++ "#L70-L88")
      t.lab-script.id
      "practise"
      "procedure"
      "guided"
      "Deploy main after updating the VM checkout"
      "Proposed ./lab deploy and separate laptop check.",
    draft "4" running "assume" "explain" "Distinguish merged code from serving code" "Old staging build explicitly specified.",
    draft "4" c.verify-deployment "practise" "apply" "Compare staging with main and replay both links" "Prepared mismatch. No deployment steps in draft.",
    draft "4" running "check" "explain" "Explain stale results after merge" "Show running revisions before and after deployment.",
    event
      end
      (plan ++ " · check, limit")
      c.verify-deployment
      "check"
      "apply"
      "unknown"
      "Compare staging with main and replay both links"
      "Show merged change and explain stale page. Workflow supplied.",
    event
      end
      (assessment ++ "#L694-L700")
      c.communicate-evidence
      "practise"
      "explain"
      "guided"
      "Distinguish prediction, observation and interpretation"
      "Example asks for the actual destination and last successful deployment revision.",
    event project swp t.git.id "practise" "apply" "unknown" "Push an individual commit" "Historical individual requirement.",
    event
      project
      swp
      t.github.id
      "practise"
      "apply"
      "unknown"
      "Open an issue-linked PR and approve a peer change"
      "SWP also requires a meaningful comment. SET approval metadata cannot establish its quality.",
  ],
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
