{
  key = "support-laptop-setup",
  title = "Offer a Nix development shell on student laptops",
  status = "Shell requirement unresolved",
  introduction = m%"
    The [handoff](https://github.com/inno-s27-set/course/blob/41a55d0001a4e49c21830c2183d8ea3127700e36/design/handoff.md#laptop-setup) makes the shell optional on student laptops unless staff provide a usable cache.
    The current Lab 1 instructions require it.
  "%,
  sections = [
    {
      heading = "Supported setups",
      text = m%"
        Target Linux and macOS on [personal laptops](../../constraints/con/personal-laptops.md).
        Recommend dual boot with native Linux for Windows users and allow Windows Subsystem for Linux (WSL).
        [Earlier reports of slow programs](../../pain-points/pp/wsl-performance.md) justify testing WSL performance but do not establish a slowdown on every laptop.

        Provide a [Nix devShell](../../delivery/lab-lifecycle.md#environment-responsibilities) with package managers such as `uv` and `pnpm`.
        It gives the group common tool versions.
        Installing the tools directly avoids the Nix setup but makes students responsible for matching versions.
      "%,
    },
    {
      heading = "What needs to change before students have a choice",
      text = m%"
        The [student checklist](../../../students/setup.md#in-class) requires `nix develop`, [Week 1](../../plans/plan/PLAN-01/plan.ncl) targets Nix use and the [readiness check](../../assessment/assessment.md#local-readiness-in-week-1) checks shell activation.
        Optional preparation before class only changes when students start.

        Before publishing the requirement, test a fresh setup with [simultaneous downloads](../../risks/risk/concurrent-downloads.md), including a cache miss.
        If students may work without Nix, the instructions, learning outcome and readiness check need an equivalent route.
        Revisit requiring the shell if a cache is available to the whole group.
      "%,
    },
  ],
} | (import "../decision.ncl")
