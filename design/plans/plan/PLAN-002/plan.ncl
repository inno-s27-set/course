{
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
  software_requirements = [
    "Supply two results links, a small Python tally test and a branch history that reveals the wrong destination. Make the deployed revision visible so students can distinguish a merged fix from a deployed fix without tracing the backend.",
  ],
  lab = {
    minutes = 180,
    routine = true,
    tasks = [
      [70, "Predict the Python tally after a switch and run the test. Which revision links to the correct results? Trace the wrong link through branch history, protect main, patch and test both links locally and check the PR diff and CI run"],
      [30, "Why is staging still stale after review and merge? Compare the deployed revision with main, deploy main and verify both destinations"],
    ],
  },
}
