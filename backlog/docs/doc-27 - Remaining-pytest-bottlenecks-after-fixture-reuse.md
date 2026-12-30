---
id: doc-27
title: Remaining pytest bottlenecks after fixture reuse
created_date: '2026-12-30T16:25:33Z'
updated_date: '2026-12-30T16:35:24Z'
labels:
  - performance
  - testing
---
## Serial profile

On 2026-12-30 at `97076f0`, the root suite passed 554 tests and 734 subtests in 320.42 s wall time. In-process Nickel evaluation took 240.84 s (75%). Peak process RSS was 6.56 GiB. This is one instrumented run. The previous run in doc-26 took 256.08 s with the same test counts. Timing variation makes call counts especially useful for comparisons.

| Group | Test time (s) | Nickel inside tests (s) |
| --- | ---: | ---: |
| Weekly plans | 78.13 | 58.29 |
| Labs | 41.80 | 37.58 |
| Wiki build | 35.08 | 29.24 |
| Exercises | 24.30 | 19.52 |
| Registry | 22.21 | 20.75 |
| Competency records | 21.65 | 19.25 |
| Briefs | 18.64 | 8.34 |
| Operation relationships | 13.56 | 12.38 |
| Operation checks | 13.48 | 12.61 |
| Tools | 11.49 | 0.00 |

These are the ten largest groups. Nickel time is included in test time. The first consumer of a shared fixture pays its initialization cost. For example, the 12.75 s for `test_all_weeks_use_local_briefs` includes loading the shared plans.

## Reproduction and comparison

Use the pinned checkouts and root Python environment described in doc-26. Wrap `nickel.run` before importing the helpers and call `pytest.main(["-q", "--durations=12"])` with a reporting plugin. Time each evaluator call including exceptions with `time.perf_counter`. Record `PYTEST_CURRENT_TEST`, the resolved entry basename from the enclosing `export_nickel` frame when present, and elapsed time. Calls outside that helper include wiki evaluation. Child process work is outside this evaluator timer.

Sum ordinary pytest setup, call and teardown report durations by file, grouping the plans directory together. Exclude nested subtest reports to avoid double counting. Measure wall time around pytest and read Linux `resource.getrusage(resource.RUSAGE_SELF).ru_maxrss` in KiB. The setup estimates below use call order within each unittest method. Confirm them with direct setup timing before changing fixtures.

For each change, compare the same selection before and after on the same machine. Record the revision, command, run count, median time, relevant call counts and outcomes. Run affected tests alone and together, then check the serial suite. Keep real validation for edited sources and preserve checkout isolation. TASK-308 separately covers memory growth and worker scaling.

## Optimization tasks

Start with the wiki and lab fixtures. Their setup costs are easy to isolate. The estimates below overlap the module totals above and include work that may still be necessary.

| Task | Evidence and scope |
| --- | --- |
| TASK-311 | Wiki setup calls the evaluator four times per load. Across 21 tests those calls took 15.97 s, including 15.19 s after the first load. Reuse the unchanged specification while keeping edits local. |
| TASK-312 | The first lab export and two exercise exports per test took 12.03 s across 28 setups. Keep the separate ten-lab isolation check, which took 12.90 s including setup. |
| TASK-313 | The earlier TASK-310 profile in doc-26 found 72 matching weekly outputs across paths taking 29.28 s. Investigate unaffected weeks in topic, checkpoint and prerequisite tests. Matching JSON alone cannot establish equivalent inputs. |
| TASK-314 | Exercise tests spent 10.27 s on 18 registry evaluations. Preserve the ability to detect local changes to imports and registry contents. |
| TASK-315 | Brief drift took 18.58 s including 8.34 s in Nickel. Tool drift took 9.77 s with no observed in-process Nickel calls. Measure the remaining stages before choosing an optimization. |

## TASK-311 wiki fixture results

On 2026-12-30, I measured `f5d9749` and the same checkout with only the wiki test fixture changed. Each row is one run on the same machine (the median is the single observation). Both passed 21 tests and 39 subtests.

| Fixture | Baseline loads | Setup Nickel calls | Setup Nickel (s) | All Nickel calls | All Nickel (s) | Module wall (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Per method | 21 | 84 | 9.97 | 171 | 17.93 | 22.03 |
| Per class with deep copies | 1 | 4 | 0.38 | 91 | 7.49 | 12.16 |

From the root, use `.venv/bin/python` with the evaluator timer above and time `pytest.main(["-q", "wiki/test_build.py"])`. Count calls with a wiki test `setUp` or `setUpClass` frame separately. Setup time here covers only the evaluator. Module wall time includes copying and subprocesses. All 87 calls outside setup remained.

A two-instance check wrapped the real `build.load` and observed one call. After `test_server_namespaces` changed a nested section, the first instance differed from the original snapshot. The class baseline and a fresh instance still matched it. Separate pytest runs passed for that test, `test_invalid_investigation_references`, `test_missing_field_cannot_resolve_from_stale_registry` and `test_title_change_keeps_bindings_and_guide_heading`. Edited checkouts still load from disk.

The serial run after the change (`.venv/bin/python -m pytest -q --durations=12`) passed 554 tests and 734 subtests in 279.23 s. The earlier serial profile used different instrumentation, so use the paired module runs to assess this change.
