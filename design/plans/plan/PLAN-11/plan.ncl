{
  coverage = import "./coverage.ncl",
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").defense,
  exam-evidence = (import "../../../assessment/exam.ncl").defense,
  key = "defense",
  status = "draft",
  title = "A maintainer challenges the explanation for a defect",
  notes = "../assessment/exam",
  swp = "Technical handover",
  requires = ["workshop"],
  level = "Analyze",
  check = "Justify predictions for both repairs aloud before running the changed case. Independently choose, run and interpret a check and explain what the possible results of the next check would mean.",
  limit = "Students may consult all diffs and choose their tools. Students who pass early in lab 10 are excused. Slot length remains provisional.",
  software-requirements = [
    "Reproduce the student’s frozen Week 10 submission with its original inputs and repairs. Keep the working source, fault changes and both repairs available. Support a changed input, requirement or observation so students can justify predictions for both repairs before running their chosen check. Preserve the submitted revision and keep any replay changes separate.",
  ],
  lab = {
    minutes = 180,
    focus = "Reproduce decisive evidence from the frozen submission. Respond to a changed input, requirement or observation under the same independence rules as lab 10.",
    tasks = [
      [150, "Time 25 individual slots of six minutes each, including scoring and transitions"],
      [30, "Allow for delays and overruns"],
    ],
  },
}
