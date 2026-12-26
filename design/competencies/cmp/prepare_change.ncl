{
  id = "CMP:prepare_change",
  key = "prepare_change",
  title = "Prepare a focused change for review",
  status = "proposed",
  expected_performance = "Given a small supplied change and unrelated local edits, the student can prepare and verify the intended set of changes for review.",
  observable_evidence = [
    "Compare the working tree and staged diff with the stated scope.",
    "Select the intended edits and leave unrelated work intact and outside the staged change.",
    "Inspect the resulting staged diff and explain each inclusion and exclusion.",
  ],
  lab_practice = "Stage the fix for the vote count while keeping a local settings edit out of the change.",
  exam = {
    coverage = "Not required",
    summary = "Selecting edits for staging",
    individual_evidence = "On a changed example, show the staged and remaining edits and justify the boundary of the proposed change.",
    minimum = m%"
      None proposed for this target.
      The applied repair in [CMP:evaluate_repairs](evaluate_repairs.md) does not establish independent staging.
      Commit and push remain guided.
    "%,
  },
  dependencies = "[Reading code](explain_transformation.md) helps identify the intended behavior change.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a prepared branch, patch, task description and Git reference.
  "%,
  rationale = "A focused diff lets a teammate review the intended fix without accidentally publishing local configuration.",
} | (import "../competency.ncl")
