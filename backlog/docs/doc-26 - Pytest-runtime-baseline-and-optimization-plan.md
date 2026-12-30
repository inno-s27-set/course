---
id: doc-26
title: Pytest runtime baseline and optimization plan
created_date: '2026-12-30T14:06:32Z'
labels:
  - performance
  - testing
---
## Where the time goes

On 2026-12-30 at revision `62e46a9`, one local serial run took **438.74 seconds** wall time.
Pytest reported 437.74 seconds, 549 tests and 734 subtests passed.
This covers the root pytest paths in `pyproject.toml`.
Standalone render checks and formatting are separate.

| Group | Seconds | Share of pytest time |
| --- | ---: | ---: |
| Weekly plans (53 tests) | 209.8 | 47.9% |
| Registry | 52.8 | 12.1% |
| Labs | 36.1 | 8.3% |
| Wiki build | 30.4 | 6.9% |
| Exercises | 17.4 | 4.0% |

The two slowest tests were `test_lecture_ownership_and_defense` (15.37 s) and `test_lecture_guide_and_lab_clock` (13.15 s).
The process used about one core and reached 10.8 GiB resident memory during sampling.
The peak and the cause of growth remain unknown.
Two short profiling runs overlapped part of this baseline, so remeasure before comparing changes.

## What to try first

1. Reuse evaluated plans for tests that read unchanged sources.
   In a separate cProfile sample of three activity tests, 70 calls to `nickel.run` took 26.64 of 31.19 seconds.
   This fraction applies to the sample only.
   `PlanTestCase.setUp` copies plans into a new directory for each test, and `load_plans` visits all 11 weeks.
   Give tests isolated mutable results and keep fresh source trees for edits.
2. Measure and reuse registry setup.
   Each of 14 registry tests copies inputs and generates the registry.
   Measure setup separately because the module total also includes assertions and exports.
3. Recheck cache misses after fixture changes.
   `export_nickel` keys exports by resolved paths and dependency fingerprints.
   Equivalent copies can miss, but identical top-level text can also resolve different imports or contracts.
   Only share results when equivalence is established.
4. Measure memory growth before recommending parallel workers.
   Compare total memory across workers and elapsed time against the improved serial suite.

## Reproduce and compare

Run from the root with the pinned submodules initialized and the same tooling available.

```sh
results=$(mktemp -d)
time uv run --frozen pytest -q --durations=0 --durations-min=0 --junitxml="$results/tests.xml"
uv run --frozen python -m cProfile -s cumulative -m pytest -q design/helpers/tests/plans/test_activities.py -k 'all_weeks_use_local_briefs or changed_vote_scenarios or direct_software_needs'
```

Run profiling separately from timing.
Sum JUnit testcase times by module and use elapsed wall time for the overall comparison.
Repeat comparable runs on the same machine and report the median, run count, revision, memory observations and test outcomes.
Check affected tests alone and together to catch shared state.
Keep coverage and validation behavior intact.
