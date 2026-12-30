---
id: doc-26
title: Pytest runtime baseline and optimization plan
created_date: '2026-12-30T14:06:32Z'
updated_date: '2026-12-30T16:01:12Z'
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

## Nickel reuse across checkouts (TASK-307)

**Keep the current path boundary.** The remaining cost justifies more work on weekly plan fixtures.
For tests that edit sources, consider reusing only weeks whose inputs the fixture can guarantee are unchanged.
Preserve fresh evaluation for affected weeks and return independent copies.
A general cache shared across checkouts would need to distinguish which import resolves to which target, including contract paths and lab qualification.

### Serial profile

One instrumented serial root run at `2d51faf` took 244.69 s on 2026-12-30.
All 550 tests and 734 subtests passed.
Of 1,548 evaluator calls from `export_nickel` (167.63 s), 1,103 succeeded (136.15 s) and 445 raised errors (31.48 s).
The successful calls formed 408 groups with no output discrepancies.
Across 104 groups, **694 cross-checkout repeats cost 88.55 s**, an optimistic ceiling of 36.2% of this run for the proposed grouping.
One further repeat used the same path and was excluded.
This is a single profile. No speedup was measured.

| Repeated entry | Calls | Evaluator seconds |
| --- | ---: | ---: |
| `plan.ncl` | 120 | 47.66 |
| `registry.ncl` | 26 | 9.29 |
| `exercise.ncl` | 64 | 6.75 |
| `lab.ncl` | 28 | 4.21 |
| Other | 456 | 20.65 |

To reproduce the estimate, wrap `nickel.run` before invoking `pytest.main(["-q"])` under `uv run --frozen python`.
For calls from `plans.export_nickel`, time only the evaluator with `perf_counter`.
On success, record the lab ID, ordered source paths (entry, optional contract and schedule), the existing fingerprint and a SHA-256 digest of the raw JSON.
Strip the repository root or temporary directory prefix (through the individual test directory for pytest fixtures).
Group by lab ID, ordered paths and sorted pairs of normalized dependency path and content digest, ignoring timestamps.
Compare each later result with the first from its group and sum evaluation time only for identical output at a different entry path.
This retrospective estimate excludes errors and retains the first evaluation.
It assumes free lookup and validation. JSON decoding, copying and other pytest work are outside the timed calls.

Peak process RSS was 7.17 GiB.
Repeated outputs accounted for 14.11 MiB of 17.97 MiB of raw JSON.
These sizes exclude Python object overhead and cannot explain how much RSS would be recovered.
The 408 distinct keys alone occupied 1.54 MiB serialized with Python’s default JSON formatting and hexadecimal hashes.
Adding a second unbounded index would retain extra keys and potentially keep decoded values alive.
Replacing the existing index could reduce duplicate values, but source metadata would still grow with distinct paths.

### Correctness probes

In temporary trees, compare the current cache and a simulated shared key with a fresh `export_nickel` call using `source_fingerprint` patched to return `None`.
Only successful exports populate the simulated cache.

| Probe | Observed result |
| --- | --- |
| Copy a main file importing `sub/mid.ncl`, which imports `leaf.ncl` | All returned 1. Changing the copied middle file returned 2. Restoring it and editing the leaf returned 333. |
| Retarget the leaf symlink | All changed from 4 to 5. |
| Apply `Number`, then replace it with `String` at the same contract path | All accepted the number and then rejected it, including in a copied tree. |
| Export `[import "left.ncl", import "right.ncl"]` with links to files containing 8 and 9, then reverse the links in a second checkout | Fresh and current results were `[9, 8]`. The shared key returned `[8, 9]` because the set of resolved files and hashes stayed identical. |
| Reverse both links in the original checkout | The current cache also returned stale `[8, 9]` there. |
| Rewrite the leaf from 1 to 7 and restore its nanosecond mtime | Both caches returned 1. Fresh evaluation returned 7. The source cache trusts size and mtime. |

The last two cases are existing invalidation gaps.
A future implementation should test these against fresh evaluation and preserve the spelling of contract imports that Nickel uses for identity.
A static import scan alone cannot prove equivalence.

## Temporary weekly plan fixtures (TASK-310)

Five tests loaded the same 11 published weeks and one partial draft.
The first, `test_draft_without_exercises_or_software_requirements`, still loads all 12 through the real loader in a dedicated clean checkout.
Each caller gets a deep copy.
The other four tests now skip 12 evaluations each, saving 48 calls that took 21.93 s in the baseline.

- `test_partial_draft` and `test_session_budgets` in `test_validation.py`
- `test_week_numbers_across_reviews` and `test_weekly_question_and_local_problems` in `test_views.py`

### Serial comparison

One instrumented root run per version on the same machine on 2026-12-30, starting at `d01cf96` and then applying the fixture changes.

| Metric | Before | After |
| --- | ---: | ---: |
| All `plan.ncl` calls | 213 | 165 |
| Evaluator time | 78.52 s | 51.32 s |
| Temporary path calls | 202 | 154 |
| Temporary path evaluator time | 74.61 s | 44.75 s |
| Repeated successful calls across paths | 120 | 72 |
| Repeated evaluator time | 57.13 s | 29.28 s |
| Expected evaluator errors | 43 | 43 |
| Serial wall time | 324.78 s | 256.08 s |
| Peak process RSS | 7.25 GiB | 6.56 GiB |
| Passed tests | 553 | 554 |
| Passed subtests | 734 | 734 |

The extra test checks isolation of nested draft and exercise data.
The 68.70 s wall-time difference includes avoided Python loading and validation work and run-to-run variation.
Even the 11 repository evaluations varied from 3.91 s to 6.57 s with unchanged outputs.
Use the 48 eliminated calls as the reproducible result. A single pair cannot establish a typical time or memory saving.

For both runs, wrap `nickel.run` before importing the helpers under `uv run --frozen python`.
Time `pytest.main(["-q"])` and individual evaluator calls with `perf_counter`.
Read Linux `getrusage(RUSAGE_SELF).ru_maxrss` in KiB after pytest returns.
For `export_nickel` calls with resolved basename `plan.ncl`, record the pytest node, resolved path, elapsed time and SHA-256 of the returned JSON or an error marker.
Count successful repeats when the parent directory name and output digest match the first occurrence at a different path.
This output comparison is simpler than TASK-307’s dependency grouping and cannot establish safe cache reuse.
Comparing calls by test, parent directory and digest or error marker showed only the 48 removals.

The remaining 72 repeats include 12 in shared topic teaching, 11 each in draft setup, wiki readings and brief drift, 10 each in checkpoint reordering and forward prerequisites, and seven single repeats.
The topic test loads its editable draft before and after adding a teaching reference.
Tests changing sources, imports or contracts keep their local loaders and production cache boundaries.
