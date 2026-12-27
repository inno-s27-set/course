let r = import "../../registry.ncl" in
let t = r.tools in
let c = std.record.map (fun _ value => value.id) r.competencies in
let latest = r.principles.latest-accepted-update.id in
let moving = r.principles.moving-preserves-total.id in
let dict = { unresolved = "Python dictionary lookup and replacement by voter key" } in
let path = { unresolved = "Executable lookup on PATH" } in
let point = fun _location _anchor => { plan = "PLAN-01", location = _location, anchor = _anchor } in
let lecture = point "lecture" "Opening demonstration" in
let lab = fun n anchor => point "lab" anchor & { exercise = "EX-0%{n}", timing = "unknown" } in
let end = point "lab" "Week 1 boundary" & { timing = "week-end" } in
let swp = point "software-project" "2026 expectations" & { timing = "unknown" } in
let weeks = "design/curriculum/weeks.md" in
let opening = weeks ++ "#L25-L34" in
let procedure = weeks ++ "#L36-L50" in
let readiness = "design/assessment/assessment.md#L670-L688" in
let setup = "design/delivery/lab-lifecycle.md#L35-L44" in
let draft = fun n => "labs/lab-01/lab/exercises/exercise-0%{n}/exercise.ncl" in
let event = fun _at _source _item _role _performance _guidance _scope _support =>
  {
    at = _at,
    source = _source,
    item = _item,
    role = _role,
    performance = _performance,
    guidance = _guidance,
    scope = _scope,
    support = _support,
    evidence = "planned"
  }
in
let prompt = fun n item role performance guidance scope support =>
  let section = if role == "check" then "Evidence check" else "Draft exercise" in
  event (lab n section) (draft n ++ " · " ++ section) item role performance guidance scope support
  & { evidence | force = "authored" }
in
{
  # Draft exercises have no scheduled operations. Anchors identify prompts only.
  operations = [],
  readings = [],
  events = [
    event
      (point "lab" "Pre-class checklist" & { timing = "before-lecture" })
      (weeks ++ "#L10-L23")
      t.terminal-and-shell.id
      "assume"
      "procedure"
      "guided"
      "Run the prerequisite check"
      "Platform guide proposed. Completion can continue in class.",
    event
      lecture
      opening
      dict
      "assume"
      "apply"
      "unknown"
      "Trace the changed voter entry"
      "Prediction precedes the proposed walkthrough.",
    event
      lecture
      opening
      latest
      "practise"
      "apply"
      "unknown"
      "Predict the current choice"
      "Two voters and one switch supplied.",
    event
      lecture
      opening
      latest
      "demonstrate"
      "apply"
      "guided"
      "Predict the current choice"
      "Step through replacement after prediction.",
    event
      lecture
      opening
      moving
      "check"
      "explain"
      "unknown"
      "Explain why the total misses a wrong distribution"
      "Two outcomes supplied.",
    event
      lecture
      opening
      r.concepts.test-oracle.id
      "check"
      "apply"
      "unknown"
      "Choose a distinguishing assertion"
      "Compare the two proposed tallies.",
    event
      (point "lecture" "Shell versus host")
      "lectures/lecture-01/session.ncl · focus"
      t.nix.id
      "practise"
      "explain"
      "unknown"
      "Compare tool availability"
      "Focus only.",
    event
      (lab "1" "Missing tool")
      (weeks ++ "#L74")
      path
      "demonstrate"
      "explain"
      "guided"
      "Locate the selected executable"
      "Contrast a fresh terminal with the project shell.",
    event
      (lab "1" "0–15 minutes")
      procedure
      c.communicate-evidence
      "demonstrate"
      "procedure"
      "guided"
      "Report a failing check"
      "Model host, command and result.",
    prompt "1" t.github.id "practise" "procedure" "unknown" "Verify repository access" "No access instructions.",
    prompt "1" t.nix.id "practise" "procedure" "unknown" "Activate the shell" "No command supplied.",
    prompt "1" t.docker.id "practise" "procedure" "unknown" "Reach the daemon" "No probe supplied.",
    prompt "1" c.communicate-evidence "check" "apply" "unknown" "Report retry and partner-only results" "Record outcomes separately.",
    event
      (lab "2" "110–135 minutes")
      procedure
      t.git.id
      "practise"
      "procedure"
      "guided"
      "Obtain a fresh checkout"
      "Guided fork and checkout. No revision selection.",
    prompt "2" t.github.id "practise" "procedure" "unknown" "Fork the repository" "Guide absent from draft.",
    prompt "2" path "assume" "procedure" "unknown" "Locate the selected executable" "Python named, lookup command absent.",
    prompt "2" t.python-interpreter.id "practise" "procedure" "unknown" "Run the counter" "Supplied counter referenced.",
    prompt "2" latest "practise" "apply" "unknown" "Predict the current choice" "Switch specified.",
    prompt "2" dict "assume" "apply" "unknown" "Trace the changed voter entry" "Needed to relate output to the update.",
    prompt "2" c.explain-transformation "check" "apply" "unknown" "Compare prediction and changed entry" "One supplied switch.",
    event
      (lab "3" "135–165 minutes")
      procedure
      t.github.id
      "practise"
      "procedure"
      "guided"
      "Review a pull request"
      "Illustrated approval steps proposed.",
    prompt "3" t.git.id "practise" "procedure" "guided" "Apply the patch" "Patch described as guided.",
    prompt "3" t.github.id "practise" "apply" "unknown" "Review a pull request" "Inspect the supplied diff.",
    prompt "3" t.terminal-and-shell.id "assume" "procedure" "unknown" "Open a fresh terminal" "Required for the repeat run.",
    prompt "3" t.nix.id "practise" "procedure" "unknown" "Activate the shell" "Repeat before the smoke test.",
    prompt "3" c.run-known-revision "check" "procedure" "unknown" "Repeat the smoke test" "Show result and repeated steps. Revision identity is not sampled.",
    event
      end
      "design/plans/plan/PLAN-01/plan.ncl · check, limit"
      t.python-interpreter.id
      "check"
      "procedure"
      "guided"
      "Locate Python and run the tally check"
      "Platform guide permitted. Record partner-only steps.",
    event end setup path "check" "procedure" "guided" "Locate the selected executable" "TA requests a fresh terminal. Project instructions allowed.",
    event end setup t.docker.id "check" "apply" "unknown" "Distinguish an unavailable daemon from an inactive shell" "Proposed individual setup comparison. Quiz timing unspecified.",
    event end readiness t.docker.id "check" "procedure" "guided" "Reach the daemon" "Proposed local script reports blocked checks separately.",
    event end readiness t.nix.id "check" "procedure" "guided" "Activate the shell" "Local readiness and CI are separate.",
    event
      (lab "3" "Readiness submission")
      readiness
      t.github.id
      "practise"
      "procedure"
      "guided"
      "Submit readiness evidence"
      "Link results in the report and submit both by PR. Completion allowed until session 2.",
    event
      swp
      "external/swp_26/Assignment_02.md#L155-L174"
      c.run-known-revision
      "practise"
      "apply"
      "unknown"
      "Verify a runnable foundation"
      "Mocks allowed. Local smoke testing covers only the tested environment.",
    event
      swp
      "external/swp_26/Assignment_03.md#L105-L110"
      t.github.id
      "practise"
      "apply"
      "unknown"
      "Review a pull request"
      "Each member must approve and comment. Guided patch review alone cannot establish comment quality.",
  ],
}
