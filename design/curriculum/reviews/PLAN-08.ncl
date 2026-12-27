let r = import "../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-08/plan.ncl" in
let lecture = "lectures/lecture-08/session.ncl" in
let ex = fun n => "labs/lab-08/lab/exercises/exercise-0%{n}/exercise.ncl" in
let point = fun loc label => { plan = "PLAN-08", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-08" & { timing = "quiz-start" } in
let end = point "lab" "Week 8 boundary" & { timing = "week-end" } in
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
    "assessment/quizzes/quiz/QUIZ-08.ncl · check %{n}"
    target
    "check"
    level
    "independent"
    task
    "Printed choices under design/assessment/assessment.md#L166-L178. No tool execution."
in
let practice = fun n target action level aid task help =>
  let section = if action == "check" then "Evidence check" else "Draft exercise" in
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
let oracle = r.concepts.test-oracle.id in
let latest = r.principles.latest-accepted-update.id in
let total = r.principles.moving-preserves-total.id in
let runs = { unresolved = "Distinguish executed checks, skips and setup failures" } in
let scope = { unresolved = "Test boundaries from isolated rule to browser journey" } in
let static = { unresolved = "Static findings versus observed runtime behavior" } in
let reset = { unresolved = "Equivalent starting state for independent patch trials" } in
let testing = "design/plans/testing.md" in
let swp = point "software-project" "2026 release acceptance" & { timing = "unknown" } in
{
  # No activity or operation IDs in the draft exercises.
  operations = [],
  readings = [],
  events = [
    quiz "1" c.inspect-stored-state "apply" "Select the latest vote per voter",
    quiz "2" c.reconcile-metric "apply" "Compute per-choice counts after a switch",
    quiz "3" c.diagnose-discrepancy "explain" "Explain a correct total with a wrong split",
    quiz "4" c.evaluate-check "apply" "Select an input distinguishing two counting rules",
    quiz "5" c.explain-transformation "apply" "Predict the branch for a valid vote",
    event
      (point "lecture" "Unit versus browser")
      (lecture ++ " · focus")
      scope
      "practise"
      "explain"
      "unknown"
      "Compare which failures each check can reveal"
      "Only a focus statement. Rendering and integration are named.",
    event
      (point "lecture" "Evidence types")
      "design/curriculum/weeks.md#L81"
      static
      "practise"
      "explain"
      "unknown"
      "Contrast static and dynamic evidence"
      "Planned coverage comparison. No worked report.",
    practice "1" t.git.id "practise" "procedure" "unknown" "Check out the workflow revision" "Passing run referenced. No command.",
    practice "1" c.run-known-revision "practise" "procedure" "unknown" "Run the original Python tests locally" "Original fixture specified. Runner invocation absent.",
    practice "1" c.interpret-ci-run "check" "recognize" "unknown" "Match local revision to workflow commit" "Record the baseline voting result before edits. No job diagnosis sampled.",
    practice "2" static "assume" "explain" "unknown" "Interpret static reports against the voting requirement" "Reports referenced without contents.",
    practice "2" c.interpret-ci-run "practise" "apply" "unknown" "Map workflow steps to the requirement" "Green run and matching source specified.",
    practice "2" total "assume" "explain" "unknown" "Explain why the switch preserves two votes" "Expected and wrong allocations supplied.",
    practice "2" c.evaluate-check "practise" "apply" "guided" "Compare a total-only assertion with the required split" "Draft supplies 2/0 and 1/1.",
    practice "2" c.evaluate-check "check" "explain" "unknown" "Bound the passing claim and give an untested case" "No additional example specified.",
    practice "3" oracle "practise" "apply" "guided" "Check both choices after the switch" "Target observations specified. Python expression left to student.",
    practice
      "3"
      { unresolved = "Adapt a Python assertion to compare both counts" }
      "assume"
      "apply"
      "unknown"
      "Edit the supplied test"
      "No assertion syntax shown.",
    practice "3" c.trace-behavior "practise" "apply" "unknown" "Match the failed journey to staging logs" "Replay through closure. Correlation fields unspecified.",
    practice "3" t.github-actions.id "practise" "procedure" "unknown" "Run the changed workflow against faulty behavior" "No trigger instructions.",
    practice "3" runs "assume" "recognize" "unknown" "Identify an assertion failure" "A setup error would not show that the changed check detected the fault.",
    practice "3" c.evaluate-check "check" "explain" "unknown" "Show the missed difference" "Present failing assertion and matching request.",
    practice "4" latest "assume" "apply" "unknown" "Derive both expected allocations" "Two voters and both switch directions specified.",
    practice "4" reset "assume" "procedure" "unknown" "Restore the fixture for each patch and direction" "Fresh fixtures required. No reset command.",
    practice "4" c.evaluate-repairs "practise" "apply" "guided" "Compare repairs on equivalent inputs" "Both directions and per-choice checks prescribed.",
    practice "4" c.evaluate-repairs "check" "explain" "unknown" "Justify a repair and remaining gap" "Compare expected and observed counts for every run.",
    event
      end
      (plan ++ " · check")
      c.interpret-ci-run
      "check"
      "apply"
      "unknown"
      "Select the strongest supported CI claim"
      "Use executed checks and name a concrete untested case.",
    event
      (point "lab" "Proposed prediction" & { timing = "unknown" })
      (testing ++ "#L36-L43")
      c.evaluate-check
      "practise"
      "apply"
      "independent"
      "Predict a separating input"
      "Proposed comparison before running patches. Draft exercise already names both directions.",
    event
      swp
      "external/swp_26/Assignment_04.md#L223-L227"
      c.interpret-ci-run
      "practise"
      "apply"
      "unknown"
      "Verify protected-branch CI evidence"
      "Run links, reports and documented exceptions required.",
    event
      swp
      "external/swp_26/Assignment_04.md#L257-L271"
      c.judge-compliance
      "practise"
      "apply"
      "unknown"
      "Document customer acceptance runs"
      "Three active scenarios. One browser replay samples only a single journey.",
  ],
}
