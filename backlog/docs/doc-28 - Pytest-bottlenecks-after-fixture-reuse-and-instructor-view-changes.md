---
id: doc-28
title: Pytest bottlenecks after fixture reuse and instructor view changes
created_date: '2026-12-30T19:20:05Z'
updated_date: '2026-12-30T19:34:47Z'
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
