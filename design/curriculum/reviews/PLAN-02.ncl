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
{
  # The drafts supply no scheduled activity IDs or ordered operations.
  operations = [],
  readings = [],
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
}
