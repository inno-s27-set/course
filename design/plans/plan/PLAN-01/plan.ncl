{
  coverage = import "./coverage.ncl",
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").setup,
  key = "setup",
  status = "draft",
  title = "A teammate cannot start the application",
  notes = "../delivery/lab-lifecycle",
  swp = "Runnable foundation",
  requires = [],
  level = "Apply",
  limit = "Use the platform guide. Defer Nix authoring and independent Git recovery.",
  lecture = import "../../../../lectures/lecture-01/session.ncl",
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
}
