let c = std.record.map (fun _ value => value.id) (import "../../registry.ncl").competencies in
let plan = "design/plans/plan/PLAN-11/plan.ncl" in
let exam = "design/assessment/exam.md" in
let grading = "design/assessment/grading.md" in
let point = fun loc when_ label =>
  { plan = "PLAN-11", location = loc, timing = when_, anchor = label }
in
let live = fun label src target level task aid =>
  {
    at = point "exam" "week-end" label,
    source = src,
    item = target,
    evidence = "planned",
    role = "check",
    guidance = "independent",
    performance = level,
    scope = task,
    support = aid
  }
in
let frozen = { unresolved = "Keep replay edits separate from the frozen submission" } in
{
  # Slot phases have no scheduled activity IDs. Use the common deadline for
  # assessed work. Phase labels preserve the instructions without implying teaching.
  operations = [],
  readings = [],
  events = [
    {
      at = point "exam" "unknown" "Before the individual slot",
      source = plan ++ " · software-requirements",
      evidence = "planned",
      item = frozen,
      role = "assume",
      performance = "procedure",
      guidance = "unknown",
      scope = "Isolate the replay workspace",
      support = "No fixed pre-session deadline or student provisioning procedure."
    },
    live
      "0–1 min · reproduce"
      (exam ++ "#L66-L68")
      c.reproduce-discrepancy
      "apply"
      "Reproduce the decisive observation"
      "Frozen work and diffs available. Only the decisive part is requested.",
    live
      "0–1 min · explain"
      (grading ++ "#L55-L57")
      c.communicate-evidence
      "explain"
      "Explain what the replay establishes"
      "Record differences from the submitted report separately.",
    live
      "1–2 min · predict"
      (exam ++ "#L69-L70")
      c.evaluate-repairs
      "changed-case"
      "Predict both repairs aloud and justify each prediction before execution"
      "TA changes one input, requirement or observation. Diffs remain available.",
    live
      "2–4 min · select"
      (grading ++ "#L59-L66")
      c.evaluate-check
      "changed-case"
      "Choose evidence that tests the predictions"
      "Any suitable method. A supplied evidence source leaves independent selection untested.",
    live
      "2–4 min · execute"
      (exam ++ "#L70-L71")
      { unresolved = "Execute a self-selected check on the changed case" }
      "changed-case"
      "Run the chosen check"
      "Tool choice is open. No particular debugger, SQL client or workflow is required.",
    live
      "2–4 min · interpret"
      (grading ++ "#L62-L66")
      c.diagnose-discrepancy
      "changed-case"
      "Explain how the observed result affects the diagnosis"
      "Compare the observation with the predictions even if it agrees with the report.",
    live
      "4–5 min · next check"
      (exam ++ "#L71-L72")
      c.evaluate-check
      "changed-case"
      "Choose a further check and explain the implications of alternative outcomes"
      "Explain possible results. A second execution is not prescribed.",
    {
      at = point "software-project" "unknown" "2026 customer handover",
      source = "external/swp_26/Artifact_Requirements.md#L584-L595",
      item = c.communicate-evidence,
      evidence = "planned",
      role = "practise",
      performance = "explain",
      guidance = "unknown",
      scope = "Communicate troubleshooting guidance and known limitations",
      support = "Historical customer-facing documentation requirement. Oral reasoning samples only part of this work."
    },
  ],
}
