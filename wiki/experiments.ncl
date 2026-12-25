{
  id = "TOPIC:experiments",
  concepts = {
    test_fixture = {
      id = "CONCEPT@TOPIC:experiments//test_fixture",
      key = "test_fixture",
      kind = "concept",
      title = "Test fixture",
      definition = m%"
        A test fixture supplies the setup a case depends on, including records, accounts, files and configuration.
        Specify how to restore it and how to check that restoration worked.
        For an upload test, confirm the account’s remaining quota and the absence of the target file before each run.
      "%,
    },
    baseline = {
      id = "CONCEPT@TOPIC:experiments//baseline",
      key = "baseline",
      kind = "concept",
      title = "Baseline",
      definition = m%"
        A baseline is a recorded reference result for a particular case.
        Run the unchanged version in each workspace before applying a [patch](patches.md).
        If the baselines disagree, compare builds, configuration and stored state before judging the change.
      "%,
    },
    controlled_experiment = {
      id = "CONCEPT@TOPIC:experiments//controlled_experiment",
      key = "controlled_experiment",
      kind = "concept",
      title = "Controlled experiment",
      definition = m%"
        A controlled experiment varies one factor of interest while keeping other relevant conditions equivalent.
        The independent variable is what you change, such as the build.
        The dependent variable is what you measure, such as bytes charged.
        Keep the account, quota, payload and initial files fixed.

        If only the second build gets a fresh account, remaining quota is a potential confounding variable.
        It could explain a difference in success rates.
        Restore the same quota and repeat before attributing the difference to code.
      "%,
    },
    repeatability = {
      id = "CONCEPT@TOPIC:experiments//repeatability",
      key = "repeatability",
      kind = "concept",
      title = "Repeatability and reproducibility",
      definition = m%"
        Check repeatability by running the same procedure again under the same conditions.
        For reproducibility, give another reader the [run record](evidence.md) and have them reconstruct the case independently.
        Compare the relevant outcomes even when request IDs and timestamps differ.
        Record variation and the number of attempts if the symptom is intermittent.
      "%,
    },
  },
  principles = {
    isolate_runs = {
      id = "PRIN@TOPIC:experiments//isolate_runs",
      key = "isolate_runs",
      kind = "principle",
      title = "State left by one run can change the next result",
      definition = m%"
        Test isolation means one case can run without inheriting another case’s effects.
        Save the evidence, restore the fixture and verify it before every independent trial.
        Within a case that tests a sequence, preserve state between its steps.
        A service restart can leave [mounted data](containers/storage.md) intact.
      "%,
    },
  },
  article = {
    title = "Designing a controlled comparison",
    sections = [
      concepts.test_fixture,
      concepts.baseline,
      concepts.controlled_experiment,
      principles.isolate_runs,
      concepts.repeatability,
    ],
  },
}
