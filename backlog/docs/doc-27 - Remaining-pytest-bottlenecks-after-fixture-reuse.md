---
id: doc-27
title: Remaining pytest bottlenecks after fixture reuse
created_date: '2026-12-30T16:25:33Z'
updated_date: '2026-12-30T17:25:43Z'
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

## TASK-312 Lab 7 fixture results

On 2026-12-30, I compared `3108a0e` with the same checkout after changing only the LabTests fixture. Both runs passed 28 tests and 99 subtests. Each row is one run on the same machine, so the median is the single observation.

| Fixture | Initial renders | Setup Nickel calls | Setup Nickel (s) | All Nickel calls | All Nickel (s) | Module wall (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Per method | 28 | 89 | 10.46 | 259 | 29.27 | 32.67 |
| Per class with file copies | 1 | 8 | 0.99 | 205 | 22.58 | 25.00 |

From the root, use `.venv/bin/python` with the evaluator timer above and time `pytest.main(["-q", "design/helpers/tests/test_labs.py"])`. Count every call with a `test_labs.py` frame named `setUp` or `setUpClass` as setup. This includes five calls beyond the three per initial render. Setup saved 81 calls and the module saved 54. Calls outside setup rose from 170 to 197, consistent with the export cache using resolved paths. Rendering the template leaves each new checkout’s paths uncached.

A two-instance check wrapped the real generator and counted one initial render. After overwriting an exercise and README and unlinking design in the first checkout, all lab files in the second matched the template byte for byte and had distinct file identities from both other trees. The second checkout passed `generate(check=True)` and cleanup removed all three trees.

Separate pytest invocations passed for missing checkpoints, swapped imports, README drift, student release and private instructions without sibling labs. The last test checked all ten private labs. The serial suite (`.venv/bin/python -m pytest -q --durations=12`) passed 554 tests and 734 subtests in 242.53 s. Individual checks overlapped part of that run. Use the paired module measurements for timing comparisons.

## TASK-313 edited plan checkouts

On 2026-12-30, I compared `a2edb1d` with the same checkout after changing `PlanTestCase`. Both runs passed 22 tests and 29 subtests. Each row is one run on the same machine, so the median is the single observation. Other test activity can affect elapsed time. The clearer result is that eleven weekly evaluations disappeared and all 42 other calls remained.

| Checkout path | Weekly calls | Weekly Nickel (s) | All calls | All Nickel (s) | Wall (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Per method | 78 | 25.69 | 120 | 31.25 | 38.75 |
| Per class with fresh files per method | 67 | 22.98 | 109 | 29.55 | 37.53 |

From the root, use `.venv/bin/python` with the evaluator timer above and time `pytest.main(["-q", "design/helpers/tests/plans/test_topics.py", "design/helpers/tests/plans/test_validation.py"])`. Count entries named `PLAN-*/plan.ncl` as weekly calls, including drafts and failures. Reusing a path within one class lets the existing export cache recheck source bytes and import targets. Each method removes its checkout on cleanup. Different classes still use different paths.

A separate check loaded the eleven weeks, left a marker file and ran method cleanup. The next instance had a clean tree at the same path. I changed the scope in PLAN-01, then replaced that edit with a forward prerequisite on `count`, then restored the plan and edited the question in a local copy of its imported lecture. Each load evaluated only PLAN-01. Repeating each load with `plans.EXPORT_CACHE` temporarily replaced by an empty dictionary evaluated all eleven weeks and returned identical data or the same cross-week error (`setup needs earlier plans for ['count']`). A third instance matched the original data with zero weekly evaluations despite a nested mutation of the earlier result. Class cleanup removed the parent directory.

The readings, repeated teaching, forward prerequisite and checkpoint reordering tests passed individually. All three tests in `design/helpers/tests/test_nickel_cache.py` passed. The serial suite (`.venv/bin/python -m pytest -q --durations=12`) passed 554 tests and 734 subtests in 260.63 s. The separate checks overlapped its early stages.

## TASK-314 exercise registry reuse

On 2026-12-30, I compared `9a5e823` with the same checkout after changing `ExerciseTests`. Each row is one fresh process on the same machine, so the median is the single observation. All runs passed 39 subtests. The first two passed the same 19 tests and the last passed 20.

| Fixture | Registry calls | Registry Nickel (s) | All calls | All Nickel (s) | Module wall (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Per method | 19 | 6.87 | 118 | 20.68 | 25.65 |
| Per class with fresh files per method | 2 | 0.65 | 96 | 13.31 | 17.89 |
| Per class including the new regression | 4 | 1.49 | 98 | 16.49 | 21.66 |

From the root, use `.venv/bin/python` with the evaluator timer above and time `pytest.main(["-q", "design/helpers/tests/test_exercises.py"])`. For the middle row append `["-k", "not registry_edits_are_local_to_one_checkout"]`. Count all resolved entries named `registry.ncl`, including the repository registry loaded by the standalone module. The 18 temporary wrappers now share one path. The existing cache checks source bytes and imports, so the fixture can recreate the writable files for each test without changing production behavior. Five other evaluations also disappeared.

The new test passed alone. It warmed the wrapper, added a local import and observed both values of a same-size edit to that import. After modifying the exercise and schedule and rebuilding the checkout at the same path, the marker file was gone, the registry matched its original value and both sources matched the fixture text. The serial suite (`.venv/bin/python -m pytest -q --durations=12`) passed 555 tests and 734 subtests in 202.93 s.

## TASK-315 brief and tool drift profiles

At `1201681` on 2026-12-30, formatter subprocesses were the largest cost in both tests on all three runs. Four brief batches took a median 4.78 s and three tool pages took 5.09 s. Briefs also paid for the first `nix build` lookup (median 1.64 s). Tools reused the resolved formatter. Other test orders can shift that lookup.

Each cell gives seconds for runs 1, 2 and 3 in order. The timer covers the pytest call phase, excluding class setup, which loads the repository plans. Each interval belongs only to the innermost measured function. Loading includes plan validation, competency loading and the registry reads inside tool rendering. Nickel, Git, Nix and the formatter executable have their own rows. Formatting in Python includes temporary files and cleanup. Other time includes the test fixture, comparisons and output I/O. Totals use unrounded values.

| Stage | Briefs | Tools |
| --- | --- | --- |
| Load in Python | 0.482 / 0.690 / 0.643 | 0.738 / 0.787 / 0.769 |
| Nickel in process | 3.585 / 4.545 / 4.614 | 0 / 0 / 0 |
| Render in Python | 0.001 / 0.001 / 0.001 | 0.034 / 0.036 / 0.034 |
| Format in Python | 0.004 / 0.005 / 0.005 | 0.002 / 0.002 / 0.002 |
| Git subprocesses | 0 / 0 / 0 | 0.171 / 0.172 / 0.177 |
| Nix subprocess | 1.575 / 1.686 / 1.640 | 0 / 0 / 0 |
| Formatter subprocesses | 3.815 / 5.139 / 4.777 | 5.081 / 5.433 / 5.090 |
| Other | 0.011 / 0.013 / 0.014 | 0.003 / 0.003 / 0.004 |
| Total | 9.474 / 12.080 / 11.694 | 6.028 / 6.434 / 6.076 |

Each baseline run made 11 Nickel calls for briefs, 111 Git calls for tools and 33 registry reads during tool rendering. Both drift tests passed in all three processes (20.77, 23.97 and 24.36 s including setup and teardown).

### Measured recommendation

Reuse formatter output within each drift test only when the ordered paths and raw text match a previous write. Keep the real formatter on both brief writes so the byte comparison still checks two independent generations. Keep all loads, renders and comparisons with disk. Both tests still detected the stale file and verified that check mode left it untouched.

A temporary probe cut formatter launches from four to two for briefs and three to one for tools. Brief call times were 9.418, 9.365 and 9.197 s (median 9.365 versus 11.694 s). Tool times were 2.583, 2.670 and 2.824 s (median 2.670 versus 6.076 s). Both tests passed each time (17.60, 19.15 and 18.43 s including setup and teardown). These are separate runs, so use the launch counts as the more reliable comparison.

This experiment assumes fixed formatter settings and the current positional calls. Reuse would hide changes in formatter behavior between writing and checking identical inputs. Keep the cache local to a single test, include any future mode arguments in the key and retain a real formatter check in integration coverage. This spike leaves the tests and generators unchanged.

### Reproduction

Save the Python block as `/tmp/profile_drift315.py`. From the repository root run each loop with the pinned checkouts and root environment from doc-26. The probe prints call counts and exclusive seconds by stage.

```sh
for run in 1 2 3; do .venv/bin/python /tmp/profile_drift315.py; done
for run in 1 2 3; do REUSE=1 .venv/bin/python /tmp/profile_drift315.py; done
```

```python
import collections, os, pathlib, subprocess, sys, time
import pytest
sys.path[:0] = ["design/helpers", "wiki"]
import plans
from render import render_briefs as briefs, render_tools as tools

@pytest.hookimpl(wrapper=True)
def pytest_runtest_call(item):
    totals = collections.Counter()
    calls = collections.Counter()
    saved = {}
    stack = ["other"]
    last = time.perf_counter()
    def tick():
        nonlocal last
        now = time.perf_counter()
        totals[stack[-1]] += now - last
        last = now
    def trace(module, name, label):
        fn = getattr(module, name)
        def timed(*a, **kw):
            key = label or pathlib.Path(a[0][0]).name
            tick()
            stack.append(key)
            calls[key] += 1
            try:
                if label == "format" and os.getenv("REUSE"):
                    key = tuple(a[0].items()) if module is briefs else a
                    writes = 2 if module is briefs else 1
                    if calls[label] <= writes or key not in saved:
                        saved[key] = fn(*a, **kw)
                    return saved[key]
                return fn(*a, **kw)
            finally:
                tick()
                stack.pop()
        patch.setattr(module, name, timed)
    with pytest.MonkeyPatch.context() as patch:
        for module in (briefs, tools):
            trace(module, "load_plans", "plans")
            trace(module, "render", "render")
        trace(tools, "load_competencies", "competencies")
        trace(tools, "load_registry", "render_registry")
        trace(plans, "nickel_run", "Nickel")
        trace(subprocess, "run", None)
        trace(briefs, "format_pages", "format")
        trace(tools, "format_page", "format")
        result = yield
        tick()
    print(item.name, round(sum(totals.values()), 3),
          {k: (calls[k], round(v, 4)) for k, v in totals.items()})
    return result

raise SystemExit(pytest.main(["-qs",
    "design/helpers/tests/test_briefs.py::BriefTests::test_determinism_and_drift",
    "design/helpers/tests/test_tools.py::ToolTests::test_drift"],
    plugins=[sys.modules[__name__]]))
```
