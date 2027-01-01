{
  key = "support-windows-users",
  title = "Recommend native Linux and allow WSL on Windows laptops",
  status = "Current platform guidance",
  introduction = m%"
    The [lab instructions](../../../students/setup.md#before-class) target Linux and macOS.
    For students starting on Windows, recommend dual boot with native Linux and allow Windows Subsystem for Linux (WSL).
  "%,
  sections = [
    {
      heading = "Why offer both routes?",
      text = m%"
        WSL lets students use the Linux tools without repartitioning their disk for dual boot.
        [Earlier reports of slow programs](../../pain-points/pp/wsl-performance.md) justify offering a native route, but do not establish WSL as the cause or show how often students lost practice time.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        On [student laptops](../../constraints/con/personal-laptops.md), time first and repeated runs of the same lab under Linux, macOS and WSL.
        Use the [documented checkout location](../../delivery/lab-lifecycle.md#environment-responsibilities) on WSL.
        If failures or delays [cut into investigation time](../../risks/risk/laptop-differences.md), review the affected setup and the recommendation.
      "%,
    },
  ],
} | (import "../decision.ncl")
