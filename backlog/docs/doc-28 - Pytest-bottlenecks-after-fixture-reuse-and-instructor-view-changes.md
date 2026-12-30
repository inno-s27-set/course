---
id: doc-28
title: Pytest bottlenecks after fixture reuse and instructor view changes
created_date: '2026-12-30T19:20:05Z'
updated_date: '2026-12-30T19:20:43Z'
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
