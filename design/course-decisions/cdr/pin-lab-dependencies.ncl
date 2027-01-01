{
  key = "pin-lab-dependencies",
  title = "Pin dependencies for each lab release",
  status = "Current release practice",
  introduction = "Each [self-contained lab](keep-labs-self-contained.md) owns the inputs needed to reproduce its starting state.",
  sections = [
    {
      heading = "Decision and cost",
      text = m%"
        Pin dependencies and images in each release.
        Keep the resolved versions with the lab so staff and students can repeat a check against the same inputs.
        A floating version can bring in fixes automatically, but it can also change the behavior students are trying to explain between two runs.

        Staff must deliberately update pins and [test affected copies](../../labs/lifecycle.md#selective-corrections).
        Pinning alone cannot ensure that every input remains available or that a [staging build](deploy-from-source.md) matches a CI build.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        During [release rehearsals](../../labs/lifecycle.md#release-rehearsals), rebuild a fresh checkout and verify the expected starting behavior.
        If a pinned input disappears or [downloads displace practice](../../risks/risk/concurrent-downloads.md), review how staff cache or distribute it before the next release.
      "%,
    },
  ],
} | (import "../decision.ncl")
