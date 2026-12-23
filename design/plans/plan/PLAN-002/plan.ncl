{
  quiz = "QUIZ-02",
  key = "revision",
  status = "draft",
  title = "The teacher still sees the wrong poll results after a merge",
  notes = "../delivery/collaboration",
  swp = "Individual contributions",
  requires = ["setup"],
  level = "Apply",
  check = "Show the merged change and verify both poll links on staging. Explain why the page was still wrong after the merge.",
  limit = "Read a supplied workflow. Defer advanced history repair and grading written reviews.",
  lecture = {
    minutes = 90,
    focus = "Protected branches make review visible but add a dependency on a partner. Compare a direct push using the same change.",
  },
} & (import "../../../../labs/lab-02/lab/plan.ncl")
