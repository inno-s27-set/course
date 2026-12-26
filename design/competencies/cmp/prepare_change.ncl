{
  id = "CMP:prepare_change",
  key = "prepare_change",
  title = "Prepare a focused change for review",
  status = "proposed",
  expected_performance = "Given a small supplied change and unrelated local edits, the student can prepare and verify the intended set of changes for review.",
  rationale = "A focused diff lets a teammate review the intended fix without accidentally publishing local configuration.",
  observable_evidence = [
    "Compare the working tree and staged diff with the stated scope.",
    "Select the intended edits and leave unrelated work intact and outside the staged change.",
    "Inspect the resulting staged diff and explain each inclusion and exclusion.",
  ],
} | (import "../competency.ncl")
