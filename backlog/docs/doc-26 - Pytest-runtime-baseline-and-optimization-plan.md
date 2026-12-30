---
id: doc-26
title: Pytest runtime baseline and optimization plan
created_date: '2026-12-30T14:06:32Z'
updated_date: '2026-12-30T20:43:49Z'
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

## Pytest memory and two workers (TASK-308)

The project now runs `uv run pytest` with two workers and `--dist loadfile` to keep each file’s fixtures together.
Use `uv run pytest -n 0` for debugging, focused tests or limited resources.
For full parallel runs, allow two free cores and preferably 11 GiB of available memory.
The 11 GiB guideline rounds up the observed aggregate peak plus a 3 GiB reserve. It is a conservative starting point, not a tested minimum.
Stay serial with less or unknown headroom, on one core, or when diagnosing order dependence.
Focused runs and higher worker counts were not benchmarked.

One full run per configuration at `d47e1b9` on 2026-12-30, serial first, on Linux with 8 available CPUs and 31 GiB RAM.
Both used Python 3.13.12, pytest 9.2.0 and py-nickel 1.19.0.

| Run | Wall time | Peak aggregate RSS | Nickel calls | Result |
| --- | ---: | ---: | ---: | --- |
| Serial | 197.73 s | 4.07 GiB | 1,273 | 601 tests and 734 subtests passed |
| Two workers | 146.75 s | 7.17 GiB | 1,350 | 601 tests and 734 subtests passed |

Two workers saved 50.98 s (1.35× speedup) and made 77 extra evaluator calls.
Both traces contained the same 601 test IDs exactly once. No isolation failures appeared in this pair.
One pair cannot establish typical speedup or rule out intermittent failures.

Counting only pytest processes, including the controller, gives peaks of 4.04 GiB serial and 4.93 GiB parallel.
At the parallel process-tree peak, a child showed the same 2.12 GiB RSS as its parent, consistent with a fork sharing pages.
Host available memory stayed above 8.6 GiB throughout both runs.

### Where serial memory grew

| Elapsed seconds | 30 | 60 | 90 | 120 | 150 | 180 | 197 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Aggregate RSS (GiB) | 0.97 | 1.31 | 1.72 | 2.32 | 2.79 | 3.44 | 4.07 |

The pytest process alone grew from 0.04 GiB at the first test to 4.04 GiB at the last evaluation.
Summing signed RSS changes across `nickel.run` calls accounts for 3.91 GiB of that growth.
The largest contributions came from plan activities (0.88 GiB), wiki builds (0.63), labs (0.60) and registry tests (0.55).
This locates when memory grew. RSS cannot distinguish live allocations from allocator retention or identify a leak.
The earlier 10.8 GiB observation predates fixture changes and was not reproduced here.

### Reproduce

Run from the repository root in fresh processes. The original comparison used a temporary installation of pytest-xdist 3.9.0. The current lockfile includes it.

```sh
uv run --frozen python -m pytest -q -n 0
uv run --frozen python -m pytest -q -n 2 --dist loadfile
```

For the instrumented comparison, add a temporary directory to `PYTHONPATH` and load a module there with `-p measure308` in both commands.
At module import, wrap `nickel.run` before helper imports. Log the current test from `pytest_runtest_setup` and record resident pages from `/proc/self/statm` before each call and in `finally`, separately per PID.
Time each command from launch through exit using a monotonic clock.
Every 200 ms, recursively follow `/proc/<pid>/task/*/children` from uv and sum resident pages across distinct live PIDs, including the controller, workers and subprocesses.
Multiply by the page size (4 KiB here) and take the largest simultaneous sum.
Sampling can miss short peaks and summed RSS can double-count shared pages.
Stop the process group if host `MemAvailable` falls below 3 GiB. Check any container limit separately.

### Proportional memory follow-up

In a second pair at the same revision, two workers used about 0.93 GiB more peak proportional set size (PSS), a 23% increase.
PSS divides shared pages among the processes mapping them, so the sum estimates the test tree’s share of resident RAM.

| Run | Peak PSS | RSS at that sample | Time of peak | Wall time |
| --- | ---: | ---: | ---: | ---: |
| Serial | 4.067 GiB | 4.071 GiB | 240.22 s | 241.22 s |
| Two workers | 4.994 GiB | 5.035 GiB | 171.25 s | 181.06 s |

Both runs passed the same 601 tests and 734 subtests. RSS and PSS peaked together in each run.
The earlier 7.17 GiB RSS spike did not recur. Its PSS is unknown.

Repeat the instrumented commands above, reading `Pss`, `Rss` and `SwapPss` together from each PID’s `/proc/<pid>/smaps_rollup` every 200 ms.
Sum each field across the tree in KiB and divide by 1,048,576 for GiB.
Keep samples with all reads successful and identical PID sets before and after traversal (1,173 of 1,205 serial and 856 of 903 parallel).
Including the other readings did not change either peak. No retained sample showed swap use by the tree.
Reads are sequential and took 58 ms and 82 ms at the respective peaks. Brief spikes may go unobserved.
