let r = import "../registry.ncl" in
{
  defense = [
    {
      item = { unresolved = "Keep replay edits separate from the frozen submission" },
      role = "assume",
      evidence = "planned",
      performance = "procedure",
      guidance = "unknown",
      anchor = "Before the individual slot",
      timing = "unknown",
      source = "design/plans/plan/PLAN-11/plan.ncl · software-requirements",
      scope = "Isolate the replay workspace",
      support = "No fixed pre-session deadline or student provisioning procedure.",
    },
    {
      item = r.competencies.reproduce-discrepancy.id,
      role = "check",
      evidence = "planned",
      performance = "apply",
      guidance = "independent",
      anchor = "0–1 min · reproduce",
      timing = "week-end",
      source = "design/assessment/exam.md#L66-L68",
      scope = "Reproduce the decisive observation",
      support = m%"
        Frozen work and diffs available.
        Only the decisive part is requested.
      "%,
    },
    {
      item = r.competencies.communicate-evidence.id,
      role = "check",
      evidence = "planned",
      performance = "explain",
      guidance = "independent",
      anchor = "0–1 min · explain",
      timing = "week-end",
      source = "design/assessment/grading.md#L55-L57",
      scope = "Explain what the replay establishes",
      support = "Record differences from the submitted report separately.",
    },
    {
      item = r.competencies.evaluate-repairs.id,
      role = "check",
      evidence = "planned",
      performance = "changed-case",
      guidance = "independent",
      anchor = "1–2 min · predict",
      timing = "week-end",
      source = "design/assessment/exam.md#L69-L70",
      scope = "Predict both repairs aloud and justify each prediction before execution",
      support = m%"
        TA changes one input, requirement or observation.
        Diffs remain available.
      "%,
    },
    {
      item = r.competencies.evaluate-check.id,
      role = "check",
      evidence = "planned",
      performance = "changed-case",
      guidance = "independent",
      anchor = "2–4 min · select",
      timing = "week-end",
      source = "design/assessment/grading.md#L59-L66",
      scope = "Choose evidence that tests the predictions",
      support = m%"
        Any suitable method.
        A supplied evidence source leaves independent selection untested.
      "%,
    },
    {
      item = { unresolved = "Execute a self-selected check on the changed case" },
      role = "check",
      evidence = "planned",
      performance = "changed-case",
      guidance = "independent",
      anchor = "2–4 min · execute",
      timing = "week-end",
      source = "design/assessment/exam.md#L70-L71",
      scope = "Run the chosen check",
      support = m%"
        Tool choice is open.
        No particular debugger, SQL client or workflow is required.
      "%,
    },
    {
      item = r.competencies.diagnose-discrepancy.id,
      role = "check",
      evidence = "planned",
      performance = "changed-case",
      guidance = "independent",
      anchor = "2–4 min · interpret",
      timing = "week-end",
      source = "design/assessment/grading.md#L62-L66",
      scope = "Explain how the observed result affects the diagnosis",
      support = "Compare the observation with the predictions even if it agrees with the report.",
    },
    {
      item = r.competencies.evaluate-check.id,
      role = "check",
      evidence = "planned",
      performance = "changed-case",
      guidance = "independent",
      anchor = "4–5 min · next check",
      timing = "week-end",
      source = "design/assessment/exam.md#L71-L72",
      scope = "Choose a further check and explain the implications of alternative outcomes",
      support = m%"
        Explain possible results.
        A second execution is not prescribed.
      "%,
    },
  ],
  workshop = [
    {
      item = r.competencies.diagnose-discrepancy.id,
      role = "check",
      evidence = "planned",
      performance = "apply",
      guidance = "independent",
      anchor = "Week 10 boundary",
      timing = "week-end",
      source = "design/assessment/exam.md#L27-L31",
      scope = "Predict conflicting observations and identify disconfirming evidence",
      support = "Access to diffs allowed.",
    },
    {
      item = r.competencies.evaluate-check.id,
      role = "check",
      evidence = "planned",
      performance = "apply",
      guidance = "independent",
      anchor = "Week 10 boundary",
      timing = "week-end",
      source = "design/assessment/exam.md#L32-L37",
      scope = "Expose an accepted violation and adapt the check",
      support = m%"
        Run the revision against both results.
        An incomplete check is promised.
      "%,
    },
    {
      item = r.competencies.evaluate-repairs.id,
      role = "check",
      evidence = "planned",
      performance = "apply",
      guidance = "independent",
      anchor = "Week 10 boundary",
      timing = "week-end",
      source = "design/assessment/grading.md#L33-L37",
      scope = "Justify candidate verdicts against the requirements",
      support = "Separately tested patches and comparison evidence required.",
    },
    {
      item = r.competencies.communicate-evidence.id,
      role = "check",
      evidence = "planned",
      performance = "explain",
      guidance = "independent",
      anchor = "Week 10 boundary",
      timing = "week-end",
      source = "design/assessment/exam.md#L43-L59",
      scope = "Report conditions, observations, decision and limits",
      support = "Proposed report prompts available.",
    },
    {
      item = { unresolved = "Confirm frozen submission revision and receipt time" },
      role = "check",
      evidence = "planned",
      performance = "procedure",
      guidance = "independent",
      anchor = "Week 10 boundary",
      timing = "week-end",
      source = "design/assessment/exam.md#L86-L99",
      scope = "Confirm receipt",
      support = "Timing sheet specifies evidence but gives no submission command.",
    },
  ],
}
