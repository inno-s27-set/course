let r = import "../../../registry.ncl" in
{
  coverage = import "./coverage.ncl",
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").access,
  check-evidence = [
    {
      item = r.competencies.diagnose-discrepancy.id,
      role = "check",
      evidence = "planned",
      performance = "changed-case",
      guidance = "unknown",
      anchor = "Week 5 boundary",
      timing = "week-end",
      locator = "check",
      scope = "Distinguish missing authentication from denied ownership",
      support = m%"
        Changed request and API contract.
        Hint level unspecified.
      "%,
    },
    {
      item = { unresolved = "Match response ID to application event" },
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "guided",
      anchor = "Week 5 boundary",
      timing = "week-end",
      source = "design/curriculum/weeks.md#L78",
      scope = "Match the response to its event",
      support = "Planned browser and documented API comparison with the same identity.",
    },
  ],
  quiz = "QUIZ-05",
  key = "access",
  status = "draft",
  title = "A teacher cannot close their own poll",
  notes = "../plans/browser",
  swp = "Customer access",
  requires = ["staging"],
  level = "Analyze",
  check = "Use the API contract and a changed request to distinguish a missing session from an authenticated user lacking permission.",
  limit = "Inspect the browser and API with disposable accounts. Defer frontend development and implementing authentication.",
  lecture = import "../../../../lectures/lecture-05/session.ncl",
  lab = import "../../../../labs/lab-05/lab/lab.ncl",
}
