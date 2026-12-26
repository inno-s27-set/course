{
  id = "CON:personal_laptops",
  key = "personal_laptops",
  title = "Personal laptops and operating systems",
  topic = "Environment and assessment",
  status = "active",
  origin = "given",
  body = m%"
    Students use personal laptops.
    University-controlled exam machines are unavailable.
    Many students start on Windows, while the existing lab plan targets Linux or macOS.

    See [environment checks](../../course-decisions/cdr/deploy_from_source.md#environment-checks).

    [Slow programs under WSL](../../pain-points/pp/wsl_performance.md) illustrate why startup checks on personal machines should include performance.
    The report gives no basis for generalizing to every Windows laptop.
  "%,
} | (import "../constraint.ncl")
