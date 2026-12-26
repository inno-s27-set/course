<!--
This file is generated. Do not edit it directly.
Edit wiki/experiments.ncl or its imports instead.
Regenerate with build.py.
-->

# Designing a controlled comparison

<a id="test_fixture"></a>

## Test fixture

A test fixture supplies the setup a case depends on, including records, accounts, files and configuration.
Specify how to restore it and how to check that restoration worked.
For an upload test, confirm the account’s remaining quota and the absence of the target file before each run.

## Baseline

A baseline is a recorded reference result for a particular case.
Run the unchanged version in each workspace before applying a [patch](patches.md).
If the baselines disagree, compare builds, configuration and stored state before judging the change.

Worked examples · [A thumbnail job succeeds on its second run](examples/second_run.md)

<a id="controlled_experiment"></a>

## Controlled experiment

A controlled experiment varies one factor of interest while keeping other relevant conditions equivalent.
The independent variable is what you change, such as the build.
The dependent variable is what you measure, such as bytes charged.
Keep the account, quota, payload and initial files fixed.

If only the second build gets a fresh account, remaining quota is a potential confounding variable.
It could explain a difference in success rates.
Restore the same quota and repeat before attributing the difference to code.

<a id="isolate_runs"></a>

## State left by one run can change the next result

Test isolation means one case can run without inheriting another case’s effects.
Save the evidence, restore the fixture and verify it before every independent trial.
Within a case that tests a sequence, preserve state between its steps.
A service restart can leave [mounted data](containers/storage.md) intact.

Worked examples · [A thumbnail job succeeds on its second run](examples/second_run.md)

<a id="repeatability"></a>

## Repeatability and reproducibility

Check repeatability by running the same procedure again under the same conditions.
For reproducibility, give another reader the [run record](evidence.md) and have them reconstruct the case independently.
Compare the relevant outcomes even when request IDs and timestamps differ.
Record variation and the number of attempts if the symptom is intermittent.

## Worked examples

- [A thumbnail job succeeds on its second run](examples/second_run.md)

[All concepts](README.md#concepts)
