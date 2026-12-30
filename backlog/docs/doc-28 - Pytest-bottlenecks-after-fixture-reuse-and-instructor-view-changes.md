---
id: doc-28
title: Pytest bottlenecks after fixture reuse and instructor view changes
created_date: '2026-12-30T19:20:05Z'
updated_date: '2026-12-30T20:16:17Z'
labels:
  - performance
  - testing
---
## Serial baseline

On 2026-12-30 at `2a900a2`, pytest passed 597 tests and 734 subtests in 207.74 s. The process used about one CPU core and reached at least 4.9 GiB resident memory in periodic samples. TASK-308 covers peak memory and worker scaling. This single run includes new instructor and explorer tests since doc-27. Use paired measurements for comparisons.

| Group | Seconds | Share of elapsed time |
| --- | ---: | ---: |
| Weekly plans | 59.28 | 28.5% |
| Labs | 23.74 | 11.4% |
| Registry | 16.41 | 7.9% |
| Competency records | 14.96 | 7.2% |
| Wiki build | 12.28 | 5.9% |
| Briefs | 12.04 | 5.8% |
| Operation checks | 10.13 | 4.9% |
| Exercises | 9.47 | 4.6% |
| Operation relationships | 8.75 | 4.2% |
| Tools | 7.22 | 3.5% |

## Reproduce the measurement

Use the root environment and pinned checkouts described in doc-26. Run from the repository root.

```sh
.venv/bin/python -m pytest -q --durations=25 --junitxml=/tmp/course-pytest.xml
.venv/bin/python - <<'PY'
from collections import Counter
from xml.etree import ElementTree
totals = Counter()
for case in ElementTree.parse("/tmp/course-pytest.xml").iter("testcase"):
    name = case.get("classname").removeprefix("design.helpers.tests.")
    totals[name.split(".")[0]] += float(case.get("time"))
for group, seconds in totals.most_common(10):
    print(group, round(seconds, 2))
PY
```

JUnit totals include setup, call and teardown for 597 cases (207.27 s combined). The individual call times below overlap those totals. Shared fixture initialization is charged to its first consumer. This run did not time Nickel separately. See doc-27 for earlier evaluator measurements and the formatter experiment.

## Follow-up work

Start with TASK-316 because it has a measured prototype. TASK-317 and TASK-318 cover separate fixture changes. TASK-319 through TASK-321 investigate where further reuse is safe. The module totals are upper bounds on savings.

- **TASK-316** — Reduce repeated formatting in brief and tool drift tests. Brief and tool drift calls took 11.78 s and 5.67 s. The TASK-315 probe in doc-27 saved about 5.7 s across the two medians. It left the tests unchanged.
- **TASK-317** — Reduce repeated registry exports in isolated registry tests. Registry tests took 16.41 s despite shared template generation in TASK-306. Each test exports from a fresh path, which can prevent reuse.
- **TASK-318** — Reduce repeated evaluation in competency record tests. Competency record tests took 14.96 s. Each method creates a fresh competency tree, including unchanged records.
- **TASK-319** — Profile remaining weekly plan evaluations by source. Plans took 59.28 s after TASK-313. The first shared load contributes to the 9.68 s local briefs test. Lecture ownership took 7.90 s and several edited checkouts took about 5 s each.
- **TASK-320** — Measure avoidable work in the ten-lab isolation test. The private instructions test took 7.39 s of the 23.74 s lab group. TASK-312 already shares the initial Lab 7 render.
- **TASK-321** — Profile repeated validation in operation checks and relationships. Operation checks and relationships took 18.89 s combined. Earlier profiling attributed most time to Nickel, but the current split is unknown.
- **TASK-308** — Measure memory growth and parallel speedup before recommending a worker count.

For each comparison, record the revision, command, run count, median time, relevant call counts and test outcomes. Use the same selection and machine for both versions. Check changed tests alone and together, then verify the full serial suite after fixture changes.

## TASK-316 drift tests

On 2026-12-30 both tests passed in three fresh processes at `6f73c9a` and three with the TASK-316 changes on the same machine. The counts below are launches of `inno-md-format-treefmt` per test in every run. Times cover the pytest call phase in seconds, including the first Nix lookup in briefs.

| Test | Launches before → after | Before | After | Median before → after |
| --- | ---: | --- | --- | ---: |
| Briefs | 4 → 2 | 10.368, 13.381, 14.246 | 10.890, 10.820, 11.180 | 13.381 → 10.890 |
| Tools | 3 → 1 | 6.427, 5.963, 6.593 | 3.079, 3.198, 2.970 | 6.427 → 3.079 |

To reproduce, save the TASK-315 Python probe from doc-27 as `/tmp/profile_drift316.py`. Change `trace(tools, "format_page", "format")` to `trace(tools, "format_pages", "format")` because tools now uses batch formatting. Run this on each version from the repository root.

```sh
for run in 1 2 3; do env -u REUSE .venv/bin/python /tmp/profile_drift316.py; done
```

Both brief writes run the formatter independently. Only the second write shares results with the checks. Tools shares its one write with both checks. The tests still render every batch and compare against disk, including after making a file stale. Reuse assumes stable formatter behavior during each test. Changes to ordered paths, raw text or mode miss the cache. A separate real formatter probe confirmed three calls for four requests covering the original text, a repeat, edited text and a switch to `prettier`.

## TASK-317 registry checkouts

On 2026-12-30, three fresh processes per version ran the same 14 tests and nine subtests on one machine. Every run passed and the call counts were constant within each version.

| Fixture | Design registry | Wiki registry | Competency records | All Nickel calls | Module wall times (s) | Median (s) |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| Fresh paths at `3e63ffe` | 8 | 3 | 139 | 198 | 14.414, 16.535, 16.236 | 16.236 |
| Stable path with TASK-317 | 2 | 1 | 84 | 135 | 10.287, 11.619, 12.713 | 11.619 |

Use `.venv/bin/python` from the root and the evaluator wrapper described in doc-27. Count each `nickel.run` including errors, grouping entries by the last two components of the resolved path in `export_nickel`. Sum the entries under `cmp/` for competency records. Time `pytest.main(["-q", "design/helpers/tests/test_registry.py", "-k", "not registry_edits_are_isolated"])` with `time.perf_counter`.

The class recreates a writable copy of its template at the same path for each test. Existing export fingerprints recheck the source and its imports. The two remaining design registry evaluations cover the original and the edited wiki title. The new regression warmed the original export, replaced the registry with a local import, observed both values of a same-size import edit and verified a clean checkout. Including this regression, one module run passed 15 tests and nine subtests in 12.161 s with 137 calls.

## TASK-318 competency record checkouts

Three fresh processes per version ran the same 17 tests and 63 subtests on 2026-12-30. All passed. Each version had identical counts across runs.

| Fixture | Unchanged records | Edited or renamed records | All Nickel calls | Module wall times (s) | Median (s) |
| --- | ---: | ---: | ---: | --- | ---: |
| Fresh paths at `9061f7f` | 217 | 76 | 293 | 12.628, 14.597, 14.986 | 14.597 |
| Stable path with TASK-318 | 22 | 76 | 98 | 4.356, 4.483, 5.797 | 4.483 |

From the root, use `.venv/bin/python` and the doc-27 wrapper around `nickel.run`. Before timing, read `design/competencies/cmp/*.ncl` into a mapping from filename to bytes. Count each call before evaluation, including failures. Classify the resolved entry from `export_nickel` as unchanged when its filename and bytes match that mapping. Time `pytest.main(["-q", "design/helpers/tests/test_competency_records.py", "-k", "not checkout_isolation"])` with `time.perf_counter`.

Each method recreates the writable design tree at the same class-local path. The existing cache checks sources and imports. All 18 tests including the new isolation regression passed individually and together with 63 subtests. Editing a source and deleting its page left both intact in the next checkout. Check mode detected drift and preserved stale pages, the index and the expectations table.

## TASK-319 weekly plan evaluations

At `6e32fd1` on 2026-12-30, six selected tests ran in collection order in a fresh process for each configuration. The first test paid for the shared baseline. Each cell under Nickel gives calls and total evaluator seconds, including failures. The pytest call phase includes that time. The rows describe this selection, so cache warmth can differ from a full suite.

| Test (abbreviated) | Pytest call (s) | Nickel | Nickel by source (calls / s) |
| --- | ---: | ---: | --- |
| All weeks use local briefs | 11.887 | 44 / 10.598 | Weekly plans 11 / 3.938, knowledge 1 / 4.312, competencies 20 / 1.095, quizzes 9 / 0.689, registry 1 / 0.371, prerequisites 1 / 0.135, SWP evidence 1 / 0.059 |
| Checkpoint reordering | 6.947 | 12 / 6.180 | Weekly plans 11 / 5.427 including PLAN-07 at 1.032, standalone Lab 7 schedule 1 / 0.753 |
| Draft without exercises | 6.283 | 12 / 5.581 | Weekly plans 11 / 5.515, new PLAN-12 1 / 0.067 |
| Lecture ownership and defense | 8.421 | 30 / 8.084 | Plans without the weekly contract 10 / 3.817, standalone labs 10 / 3.193, lecture sessions 10 / 1.074 |
| Shared topics and repeated teaching | 6.026 | 13 / 5.555 | Weekly plans 11 / 5.418, PLAN-12 before and after the edit 2 / 0.138 |
| Forward prerequisite | 5.859 | 11 / 5.564 | Weekly plans 11 / 5.564 including PLAN-01 at 0.735 |

Comparing each entry and contract with their recursive source fingerprints showed where the inputs actually differed. For this comparison only, express paths relative to the checkout, retaining file digests and ordered import targets. Never use that normalization for cache lookup. Nickel resolves imports relative to real paths and can distinguish aliases.

- Reordering the checks changed only `labs/lab-07/lab/exercises/exercise-04/exercise.ncl` in the 76-file PLAN-07 fingerprint. Preserve the independent before-edit schedule load and the edited evaluation. Copying ten labs also redirects imports for other weeks. Their bytes match, but a clean symlinked checkout cannot stand in for those local files.
- The standard draft adds PLAN-12. Adding the named-volume introduction changes only that entry among its 63 fingerprint files. The second topic load already reuses weeks 1–11. The forward reference to `count` changes only PLAN-01 among its 73 files. Keep cross-week validation on each load to detect the ordering error.
- Lecture ownership compares composition against independently exported labs and inspects sessions. Its ten plan expressions omit the weekly contract, so substituting the validated baseline would change the check. The first knowledge export is expensive but occurs once.

### Comparison and recommendation

All six tests passed in each run, including the expected prerequisite error. Each configuration has one wall-time sample. The call counts are more useful than the timing differences for estimating repeatable savings.

| Export behavior | Nickel calls | Nickel seconds | Wall seconds |
| --- | ---: | ---: | ---: |
| Forced misses | 342 | 105.953 | 111.885 |
| Current cache | 122 | 41.563 | 45.569 |
| Current cache with a shared checkout path (temporary probe) | 100 | 31.855 | 35.996 |

The best measured opportunity is to rebuild the draft, topic and prerequisite trees sequentially at the same private path. The probe saved 22 evaluations and about 9.6 seconds overall. Topics evaluated only the changed PLAN-12 (0.058 s), and the prerequisite case evaluated only PLAN-01 (0.768 s). This keeps the production cache key, independent input files and full validation. Reserve the path exclusively per worker, clean it between uses and give nested loads a separate directory. Verify isolation and alternate test orders before adopting this fixture. The spike leaves the tests unchanged.

### Reproduce the profile

Use the root `.venv/bin/python` with `design/helpers` first on `sys.path`. Import `plans` and time `plans.nickel_run` in a `try/finally` using `time.perf_counter`. Outside the timer, log `PYTEST_CURRENT_TEST`, `resolved`, `resolved_contract` and `fingerprint` from the calling `export_nickel` frame. Sum by test and entry type. Record ordinary pytest call durations from `pytest_runtest_logreport` and wall time around this invocation.

```python
pytest.main([
    "-q", "design/helpers/tests/plans", "-k",
    "all_weeks_use_local_briefs or checkpoint_reordering or draft_without_exercises "
    "or lecture_ownership_and_defense or shared_topics_and_repeated_teaching "
    "or forward_prerequisite",
])
```

For the uncached run, set `plans.EXPORT_CACHE` to a fresh `dict` subclass whose `__contains__` always returns `False`. This preserves fingerprints, deep copies, higher-level fixtures and validation while forcing every export to evaluate. For the separate probe, keep the real cache and assign one process-local temporary path to `TopicTests.checkout` and `PlanValidationTests.checkout` at the start of each method’s setup. Build `_draft_baseline` at this path using `_checkout`, `write_draft` and `load_plans`, removing the tree in `finally`. Fall back to the original private draft directory if the path is occupied. Leave per-method setup and cleanup intact.

## TASK-320 isolated private labs

Keep all ten isolated checkouts and their independent exercise comparisons. At `3aa653b` three fresh processes each passed one test and ten subtests. The pytest call took 6.242, 6.988 and 8.323 s. In the middle run Nickel used 6.676 s (95.5%), split between ten schedules (2.572 s) and 38 standalone exercises (4.105 s). Setting up all ten checkouts took just 14 ms. Even eliminating setup and cleanup entirely would save under 25 ms in that run. The separate pytest setup phase had a median of 1.018 s and includes the public Lab 7 template.

Each column reports its own median in milliseconds across three runs, except for the invariant call count. The intervals are disjoint. Sums of per-lab medians can differ from the median of totals.

| Lab | Setup | Nickel calls | Nickel | Other generation | Cleanup and reporting |
| --- | ---: | ---: | ---: | ---: | ---: |
| 01 | 1.23 | 4 | 800.10 | 29.87 | 0.66 |
| 02 | 1.27 | 5 | 1042.06 | 39.64 | 0.60 |
| 03 | 1.20 | 5 | 1265.40 | 36.91 | 0.90 |
| 04 | 1.17 | 4 | 973.86 | 34.45 | 0.80 |
| 05 | 1.37 | 5 | 165.41 | 15.57 | 0.58 |
| 06 | 1.19 | 5 | 170.96 | 16.64 | 0.59 |
| 07 | 1.71 | 5 | 1530.71 | 43.57 | 0.64 |
| 08 | 1.32 | 5 | 177.88 | 18.48 | 0.65 |
| 09 | 1.53 | 5 | 188.42 | 18.29 | 0.62 |
| 10 | 1.63 | 5 | 179.31 | 20.67 | 1.02 |

All 48 entry files had distinct content digests. Five files under `design/` appeared with the same paths and digests in every fingerprint — `catalog-contracts.ncl`, `contracts.ncl`, `labs/draft.ncl`, `labs/exercise.ncl` and `registry-ids.ncl`. They are dependencies inside larger evaluations. Sharing the checkout path would still leave 48 distinct exports.

All 38 exercise sources also appeared in their respective schedule fingerprints. The generator exports each exercise directly under `spec.ncl` and compares both student and TA renderings with the scheduled version. Reusing the scheduled value would compare it with itself and hide swapped imports. The separate `test_swapped_imports_cannot_overwrite_student_pages` regression passed. Preloading schedules from the full checkout would also allow sibling imports that these tests must reject.

To reproduce, run this selection three times in fresh processes from the root.

```sh
.venv/bin/python -m pytest -q design/helpers/tests/test_labs.py::LabTests::test_private_instructions_render_without_sibling_labs
```

For the split, use a temporary pytest plugin at collection time. Wrap `LabTests.subTest`, the test module’s `generate` and `plans.nickel_run` with `time.perf_counter`. Within each subtest, measure setup until entry to `generate(check=True)`, then cleanup and reporting from its return until subtest exit. Check that the lab has no siblings. Subtract the sum of nested Nickel durations from generation to get the remaining time, which includes fingerprinting, validation, rendering and file checks. Save the calling `export_nickel` frame’s resolved entry and fingerprint outside the Nickel timer. Compare entry digests and intersect the sets of dependency paths and digests. Use `pytest_runtest_logreport` for the outer phase durations.

## TASK-321 operation checks and relationships

At `607bc3e`, each selection passed three times in fresh processes. Counts were constant. Durations are independent medians in seconds. Remaining time is wall time minus Nickel within each run and includes collection, Python validation, fingerprinting, copies and instrumentation.

| Selection | Tests | Nickel calls | Distinct inputs | Expected Nickel failures | Nickel (s) | Remaining (s) | Wall (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Checks | 82 | 97 | 85 | 73 | 9.888 | 0.843 | 10.731 |
| Relationships | 103 | 118 | 117 | 97 | 8.127 | 1.375 | 9.502 |
| Both | 185 | 215 | 201 | 170 | 17.006 | 2.100 | 19.106 |

All 170 failing inputs were distinct and took a combined median of 12.883 s. The checks include 47 invalid contract variants, 14 forbidden owner fields, nine obsolete quiz fields and three tool declarations. Relationships varies the contract and operation fields, including 30 invalid performance cases across learning and assessment. Keep each rejection independent. Batching failures could stop at the first error, and a shared Python result would skip the Nickel contract.

Only three groups of successful exports repeated across temporary paths.

- The plan and lab owners each passed seven times before adding a different forbidden field. The twelve extra valid evaluations cost about 0.907 s per combined run. If pursuing that saving, try a private path per owner with a fresh valid write before each mutation. Verify all 14 edits still fail after warming the valid export and that cases work alone and in shuffled order. Avoid a shared writable path across workers.
- The Demonstration format, parent relationship and exact quiz cases exported the same operation fixture with absolute imports. The two later exports cost about 0.334 s combined. Keep their private files and independent results. The parent test rewrites its source four times and the quiz test mutates nested data. The original fixture with relative imports is a different input.

These estimates sum evaluator time after the first call in each group. They are upper bounds for eliminating those calls, without accounting for replacement work. No fixture or cache changed.

### Reproduce the measurement

From the root use `.venv/bin/python` with `design/helpers` first on `sys.path`. Set `a = "design/helpers/tests/test_operation_checks.py"` and `b = "design/helpers/tests/test_operation_relationships.py"`. Repeat the sequence `pytest.main(["-q", a])`, `pytest.main(["-q", b])`, `pytest.main(["-q", a, b])` three times, starting a new process per invocation.

Time each invocation and wrap `plans.nickel_run` with `time.perf_counter`, recording duration in `finally` even on exceptions. Outside the evaluator timer record the test, success or failure and the calling `export_nickel` frame’s `resolved`, `resolved_contract` and `fingerprint`. For analysis only, replace the entry filename and directory with one placeholder in the fingerprint path column. Group by contract and sorted fingerprint rows retaining every file digest, dependency path and ordered import target. All calls had fingerprints. Keep real paths for cache lookup.

## TASK-322 weekly checkout reuse

On 2026-12-30, the six TASK-319 cases passed in three fresh processes per version on the same machine. Use the TASK-319 selection and profiler with the ordinary export cache. Time `pytest.main` and count calls to `plans.nickel_run`. The weekly column counts calls using the `design/plans/plan.ncl` contract. Counts were constant across runs.

| Fixture | Weekly calls | All Nickel calls | Wall times (s) | Median (s) |
| --- | ---: | ---: | --- | ---: |
| Separate paths at `dc91725` | 58 | 122 | 41.859, 42.889, 51.495 | 42.889 |
| Shared draft path | 36 | 100 | 40.917, 38.034, 40.359 | 40.359 |

The 22 avoided evaluations are the 11 unchanged weeks and original draft in topics, plus weeks 2–11 in the prerequisite test. Only the edited PLAN-12 and PLAN-01 evaluated in those two tests. The named volume appeared in the teaching map and validation rejected the forward prerequisite. The checkpoint test still evaluated the original Lab 7 schedule and all 11 weeks with local labs, including the edited PLAN-07 dependency. The lecture comparison retained all 30 independent exports.

Median wall time fell by 2.530 s. Timings varied more than the saving. The first two shared-path runs used implicit cleanup of the worker's temporary directory. The last used explicit cleanup at process exit, outside the timer. Every run rebuilt and removed the editable tree per use. An occupied path gives a nested load its own directory, so other test orders can see fewer cache hits.

## TASK-323 operation owner reuse

On 2026-12-30, three fresh processes per version passed each selection. Counts were constant. Each owner case still exported a valid input before adding one forbidden field. The fixture rebuilt that file at a stable path within each worker and removed it after each case.

| Selection | Version | Valid owner calls | All Nickel calls | Expected failures | Wall times (s) | Median (s) |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| 14 owner cases | `25e974f` | 14 | 28 | 14 | 4.218, 3.437, 3.183 | 3.437 |
| 14 owner cases | Reused paths | 2 | 16 | 14 | 2.291, 2.151, 1.541 | 2.151 |
| Both modules, 185 tests | `25e974f` | 14 | 215 | 170 | 22.937, 23.199, 22.199 | 22.937 |
| Both modules, 185 tests | Reused paths | 2 | 203 | 170 | 22.515, 23.752, 36.750 | 23.752 |

Each valid owner reached Nickel once per worker. All 14 mutations reached Nickel and violated the contract. The lab diagnostic also named the extra field. The full set of 170 distinct failing fingerprints matched across all six combined runs. The owner median fell by 1.286 s. The combined median rose by 0.815 s amid substantial timing variation, so these runs establish no overall speedup.

Use the TASK-321 profiler above with the two modules together. Run the baseline three times, then the changed version three times. For the focused comparison, copy each version of `test_operation_checks.py` to its own temporary directory, keep `design/helpers` on the import path and select `::test_only_exercises_and_quizzes_define_checks`. Alternate baseline and changed versions for three pairs. This focused comparison ran while the serial suite was active. Two additional concurrent processes shuffled the 14 cases with seed 323, verified that teardown removed each file and used disjoint paths.
