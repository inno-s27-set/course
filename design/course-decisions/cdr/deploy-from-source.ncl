{
  key = "deploy-from-source",
  title = "Deploy to staging from source over SSH",
  status = "Accepted for practice labs",
  introduction = "Accepted for SET staging labs.",
  sections = [
    {
      heading = "Context",
      text = m%"
        Students need to connect a tested revision to the behavior they observe on [their staging VM](../../constraints/con/staging-vm-resources.md).
        [Network access](../../constraints/con/deployment-access.md) rules out relying on direct deployment from hosted CI.
      "%,
    },
    {
      heading = "Decision",
      text = m%"
        Use GitHub Actions for builds and tests.
        Students connect over SSH, update the checkout from [their practice fork](#practice-forks) and run Docker Compose on the VM.
        They verify the deployed revision and troubleshoot failures.

        The [lab plan](../../delivery/verify-release.md#early-staging-exercises-proposal) introduces a supplied command before students perform the steps manually.
        Measure build time and test [retry behavior](../../delivery/lab-lifecycle.md#repeatable-staging-deployment-proposal) within the [lab budget](../../constraints/con/investigation-time.md).
      "%,
    },
    {
      heading = "Practice forks",
      text = m%"
        Students fork [practice repositories](../../labs/lifecycle.md#repository-isolation) into personal GitHub accounts.
        A public fork lets the VM [clone over HTTPS](../../delivery/verify-release.md#getting-the-script-onto-a-basic-vm) without GitHub credentials.
        Keep unreleased incidents and solutions out of public forks.
        The [exam](../../assessment/exam.md#lab-10) uses an assigned repository.
      "%,
    },
    {
      heading = "Environment checks",
      text = m%"
        Test [laptop setup](support-laptop-setup.md) before making it a prerequisite.
        Build from the [pinned inputs](pin-lab-dependencies.md) and run the application and checker together within the [VM budget](../../constraints/con/staging-vm-resources.md).
        See [HTTP on staging](use-http-on-staging.md) for the limits on credentials, data and cleanup.
      "%,
    },
    {
      heading = "Alternatives and consequences",
      text = m%"
        | Approach                       | Network dependency                                  | Cost or benefit                                                                           |
        | ------------------------------ | --------------------------------------------------- | ----------------------------------------------------------------------------------------- |
        | Pull source on the VM          | VM needs access to the repository and build inputs. | Students can inspect each step. A rebuild takes time and can differ from CI.              |
        | Pull a prebuilt image          | VM needs registry access.                           | A pinned image can reuse the tested artifact. Publishing and accessing images adds setup. |
        | Deploy directly from hosted CI | Runner needs a reliable route to the VM.            | Reduces manual steps but makes deployment depend on connectivity we cannot guarantee.     |

        Pulling an image remains feasible.
        For SET, source deployment makes the checkout and build visible to students.
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        Checking the deployed revision helps students connect a change to observed behavior for [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).
        It can expose a stale checkout in [RISK:staging-build-failure](../../risks/risk/staging-build-failure.md), though rebuilding still costs time.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        If a practice repository must contain restricted material, reassess public forks before distributing it.
        Reconsider image delivery if rebuilding regularly exceeds the lab budget or the course needs to demonstrate promotion of an identical tested artifact.
      "%,
    },
  ],
} | (import "../decision.ncl")
