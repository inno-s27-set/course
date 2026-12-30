# Weekly evidence inventory before migration

This is the TASK-245 snapshot at `c02bcdba065400927b3560a2c6009ebcd8e53efd`.
The following sections describe that snapshot until [Results after migration](#results-after-migration).
The old loader accepted absent files, so a successful render alone could not establish that evidence survived.

## What each file adds

Counts refer to exported review records, after Nickel helpers expand.
Schedule counts all planned occurrences before merging.
Knowledge counts the subset in the [Nickel index](../knowledge-index.ncl).
Ops and Local count operation records and their individual requirements.
Subjects and Edges count intrinsic records and their individual requirements.
Limits counts review boundaries.
Planned and Authored split **only** the added events and local requirements.
Unresolved counts occurrences among those two streams, including repeated descriptions.
Prompts counts final revision rows, including the closing review in each of Weeks 10 and 11.

| File    | Schedule | Knowledge | Events | Ops | Local | Subjects | Edges | Assumptions | Limits | Planned | Authored | Unresolved | Prompts |
| ------- | -------- | --------- | ------ | --- | ----- | -------- | ----- | ----------- | ------ | ------- | -------- | ---------- | ------- |
| PLAN-01 | 6        | 0         | 34     | 0   | 0     | 1        | 1     | 1           | 9      | 19      | 15       | 5          | 15      |
| PLAN-02 | 6        | 0         | 34     | 0   | 0     | 1        | 1     | 1           | 9      | 16      | 18       | 8          | 16      |
| PLAN-03 | 62       | 24        | 16     | 13  | 14    | 2        | 2     | 2           | 13     | 25      | 5        | 18         | 19      |
| PLAN-04 | 50       | 15        | 16     | 12  | 14    | 1        | 2     | 2           | 14     | 27      | 3        | 13         | 14      |
| PLAN-05 | 8        | 1         | 31     | 0   | 0     | 1        | 1     | 1           | 18     | 12      | 19       | 10         | 11      |
| PLAN-06 | 5        | 0         | 28     | 0   | 0     | 1        | 1     | 1           | 16     | 11      | 17       | 11         | 8       |
| PLAN-07 | 118      | 31        | 27     | 16  | 17    | 1        | 1     | 2           | 19     | 15      | 29       | 10         | 46      |
| PLAN-08 | 6        | 2         | 29     | 0   | 0     | 1        | 1     | 2           | 18     | 11      | 18       | 6          | 11      |
| PLAN-09 | 5        | 1         | 25     | 0   | 0     | 1        | 1     | 3           | 18     | 13      | 12       | 8          | 7       |
| PLAN-10 | 11       | 1         | 27     | 0   | 0     | 1        | 1     | 2           | 19     | 12      | 15       | 5          | 2       |
| PLAN-11 | 0        | 0         | 9      | 0   | 0     | 0        | 0     | 2           | 16     | 9       | 0        | 2          | 1       |
| Total   | 277      | 75        | 276    | 41  | 45    | 11       | 12    | 19          | 169    | 170     | 151      | 96         | 150     |

All eleven files have empty `readings`, `entry` and `diagnostics`.
No populated field needs moving from these arrays.
Keep the ability to express passage, assignment, completion, teaching and demands, justified entry by scope and separate observed evidence.
An empty array establishes none of these.

## Field ownership

Apply each rule to every row in the table above.
“Unique” means the scheduled occurrence cannot supply the whole fact, even when the cited material already contains the wording.
The overlap list below gives the exceptions for repeated actions.

| Exported field                                                     | Classification and destination                                                                                                                                                                                                                                                                                                                             |
| ------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Every `at.plan` and `through.plan`                                 | Derived from the importing week. Validate the reference before retiring the copy.                                                                                                                                                                                                                                                                          |
| `events.at` and `operations.at` identifiers                        | Derive location and qualified exercise, activity, operation or check from the owner where linked. Preserve the selected point, including 146 event exercise references, 25 activity references, 18 operation references and 13 checks. All 41 operation records identify an activity and operation, 36 also an exercise. Keep external locations explicit. |
| `at.anchor`                                                        | Duplicated when equal to activity or check (41 operations, 18 activity events and 8 check events). Derive those labels. Keep other labels as source locators with the prompt, including seven activity-level evidence checks. Never order by label.                                                                                                        |
| `events.at.timing`                                                 | Unique placement or unresolved order. Keep 45 quiz starts, 27 week ends, one before lecture and 144 explicit unknowns with their prompts. For the other 59 use the existing point rules.                                                                                                                                                                   |
| `events.item`, `role`, `evidence`                                  | Unique action and stream except for repeated facts below. Attach lecture events to the slide or activity, lab events to the exercise, operation or checkpoint, quiz and exam events to assessment records and Software Project demands to external evidence. Keep an explicit explanation distinct from a legacy introduction.                             |
| `events.performance`, `guidance`, `scope`, `support`               | Unique refinements on the same action. Reuse matching scheduled guidance. Preserve unknowns, the decision being sampled and supplied help. Scope also supplies revision wording and participates in preparation matching.                                                                                                                                  |
| `events.source` and both kinds of `requires[].source`              | Derive the owning file when it is the cited source. Keep distinct citations, line ranges, passage or prompt selectors and cross-file evidence with the action or edge. A schedule ID alone cannot replace a citation.                                                                                                                                      |
| `operations.evidence`, `guidance`, `support`                       | Unique context shared by the operation’s requirements. Reuse identical guidance from that operation within its stream. Keep supplied help and authored evidence explicit.                                                                                                                                                                                  |
| `operations.requires[].item`, `performance`, `reason`              | Unique local demands on the specific operation, with two repeated Git links below. Derive the assume role. Keep both the required performance and why this step needs it.                                                                                                                                                                                  |
| `intrinsic.item`, `requires[].item`, `performance`, `reason`       | Unique course-wide edges. Move the four principle subjects in Weeks 1, 3 and 4 to shared subject dependencies and the seven competency subjects to SET expectations. Preserve both prerequisites of loopback-only publication. Neither week nor activity sequence limits these edges.                                                                      |
| Every `item.unresolved`                                            | Unresolved. Retain the exact description and citation until identified, including 96 event or local uses, five intrinsic targets and two assumptions. Never grant teaching credit by matching text.                                                                                                                                                        |
| `assumptions.item`, `scope`, `source`                              | Unique scoped claims for the assumptions catalogue with references from the relevant week. Repeated competency IDs have different contexts. Keep separate from justified entry and diagnostics.                                                                                                                                                            |
| `reviews.through.location`, `timing`, `anchor`                     | Unique review cutoff with its evidence. Preserve 150 week ends and 19 quiz starts, including the boundary label. Derive a label only where an owner supplies it.                                                                                                                                                                                           |
| `reviews.items`, `evidence`, `scope`, `status`, `limits`, `source` | Unique cumulative judgments with the reviewed source, referenced from the plan. Keep 648 item references and all three empty lists. Preserve stream, scope, citation and caveats together. Keep private judgments out of student materials.                                                                                                                |

Neither kind of requirement populates optional `scope`.
The three complete boundaries cover the absent Week 1 quiz and Week 11 format and participation.
All have empty item lists.
The remaining boundaries are 74 planned partial, 66 authored partial and 26 authored unavailable.
None licenses an item-level finding of absence.

## Repeated facts and distinct actions

Use one-based positions in each exported array.
Compare canonical item, week and resolved [position](../../helpers/course_coverage.py) within the week, excluding unknown positions.
Inspect role, action and evidence stream before combining anything.
The Nickel index covers concepts and principles only.
Use the full schedule for tools, competencies and levels.

| Same planned action                            | Retire the repeated link once the owner carries the detail                                                                                                |
| ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PLAN-03 operations 10 and PLAN-04 operations 8 | Git is already required at `apply-mount-patch` and `advance-checkout` respectively. Keep each procedure, patch support, reason and citation.              |
| PLAN-04 events 9                               | Guided SSH practice at `check-viewer-binding` already opens the viewer. Keep the tunnel example, release caveat and revision prompt.                      |
| PLAN-05 events 6                               | The debugger demonstration is listed in the lecture and described in its focus. Keep the session lookup steps and guided procedure on that demonstration. |

Six more same-role matches cross streams.
PLAN-03 events 9 records authored Compose practice.
PLAN-07 events 6 and 11 record authored composite-key and test-oracle practice.
PLAN-07 operations 6, 7 and 8 record authored requirements for the composite key, browser tools and locating code.
Share the operation reference while retaining evidence in each stream, including independent guidance at operation 8 where the schedule leaves guidance unknown.

The remaining same-position matches differ in role.

- PLAN-01 events 7 asks students to compare shell availability alongside a Nix demonstration.
  PLAN-04 events 8 asks for a destination prediction alongside a lecture introduction.
  Keep both actions in each week without inferring order.
- PLAN-04 operations 6 and PLAN-07 operations 5, 14 and 15 identify prior demands within practice.
  PLAN-07 events 13 adds practice where the schedule requires a composite key.
  Preserve the distinction between using prior knowledge and learning through practice.
- PLAN-07 events 7 and 8 identify explanations alongside planned practice.
  Events 6 and 7 even share the same operation.
  Selecting a row and explaining the need for two IDs elicit different evidence.

A shared item elsewhere in the week is weaker evidence.
PLAN-09 events 10 demonstrates filtering in the lab while the schedule lists a lecture demonstration.
A competency and one of its indicator levels also differ.
For PLAN-07 events 19, keep the row comparison prompt alongside the checkpoint’s assessed level.
Within the reviews, PLAN-01 events 3 and 4 share a scope but distinguish student prediction from demonstration.

## Missing contract fields

The [teaching contracts](../../contracts.ncl) already carry operation actions, results, roles, item links and support.
Checks carry evidence, limits, sampled items and levels.
Knowledge actions and changed-case flags refine some uses.
The migration still needs the following information.

- For TASK-246, allow multiple sourced actions per item and point, with stream, precise lifecycle role, demanded performance, guidance, support, scope and prompt locator per action.
  Preserve draft prompts without scheduled operations and explicit unknown timing.
  A knowledge action alone cannot establish preparation or authored practice.
- For TASK-247, represent unresolved targets, sourced and reasoned local and shared edges with performance, scoped entry justifications, diagnostics, assumptions and cumulative review boundaries.
  Provide stable references for decision scope and external evidence.
  Keep incomplete review distinct from a negative finding.
- For TASK-248, resolve local and qualified IDs consistently and derive report links from owners.
  Keep linked citations and revision prompts when collapsing duplicate occurrences.
  Compare both streams independently before removing the loader.

## Reproduce the baseline

Use the pinned commit above in a separate instructor checkout with its pinned labs and lectures.
The committed [coverage](https://github.com/inno-s27-set/course/blob/c02bcdba065400927b3560a2c6009ebcd8e53efd/design/coverage.md) and [revision](https://github.com/inno-s27-set/course/blob/c02bcdba065400927b3560a2c6009ebcd8e53efd/design/revision.md) pages at that revision preserve the exact rows, prompt text, source links and ordering.
From the repository root, run the following with the [design environment](../../helpers/README.md).
Keep the exported files local because they include instructor evidence.

```sh
base=c02bcdba065400927b3560a2c6009ebcd8e53efd
test "$(git rev-parse HEAD)" = "$base" || exit 1
uv run python -B design/helpers/render/render_coverage.py --check
uv run python -B design/helpers/render/render_revision.py --check
uv run pytest -q design/helpers/tests/test_knowledge.py::KnowledgeTests::test_course_decisions
out=$(mktemp -d)
git show "$base:design/coverage.md" > "$out/coverage.md"
git show "$base:design/revision.md" > "$out/revision.md"
PYTHONPATH=design/helpers uv run python -B - "$out" <<'PY'
from dataclasses import asdict
import json
from pathlib import Path
import sys
from course_coverage import load_course

course = load_course()
assert set(course.reviews) == {f"PLAN-{n:02}" for n in range(1, 12)}
for name, rows in (
    ("events", map(asdict, course.events)),
    ("demands", map(asdict, course.demands)),
    ("reviews", (dict(plan=p, **r) for p, r in sorted(course.reviews.items()))),
):
    with (Path(sys.argv[1]) / f"{name}.jsonl").open("w") as output:
        for row in rows:
            print(json.dumps(row, sort_keys=True, ensure_ascii=False), file=output)
PY
echo "$out"
```

The export retains every demand path, supporting events, both judgments, uncertain order and raw review fields.
Compare the two Markdown files with the new renders using `git diff --no-index` for each pair.
Trace changed findings by stream, triggering point, item and prerequisite path in the export.
Check weekly limits and source destinations even when totals agree.
Explain each intentional difference, including removed duplicates.

| Stream   | Events | Direct demands | Indirect paths | Unknown severity | OK  |
| -------- | ------ | -------------- | -------------- | ---------------- | --- |
| Planned  | 447    | 367            | 89             | 451              | 5   |
| Authored | 151    | 147            | 25             | 171              | 1   |

Of 628 paths, 439 have both judgments unknown, 174 have earlier introduction only, nine have sufficient preparation with unknown introduction and six have both earlier introduction and sufficient preparation.
There are no demand errors or warnings.
Five introduction-only warnings appear separately.
The catalogue has 94 registered items and 56 uncatalogued requirements.
Revision has 148 teaching rows and two closing reviews.

## Results after migration

TASK-248 compared both reports with the snapshot above.
Immediately before the switch, only the edit notice and eleven review links differed from that snapshot.
At that revision the [weekly plans](../../plans/README.md) imported all 169 limits and 19 assumptions.
TASK-258 later retired the review files.
Plans retain the scoped assumptions directly.

Comparing paths by week, evidence stream, ordered items and roles, resolved position, severity and both judgments left 625 matches and three duplicate paths.
The 443 planned and 151 authored events retain the six cross-stream matches.
All six OK findings and five introduction-only warnings remain.
The other 619 paths have unknown severity.
Revision now has 147 teaching rows and two closing reviews.

| Week      | Demand paths before and after | Changes                                                                                                                                                                                                                                                                                     |
| --------- | ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1, 2      | 34 → 34, 39 → 39              | No changes to findings or prompts.                                                                                                                                                                                                                                                          |
| 3         | 100 → 99                      | Git at `apply-mount-patch` now has one requirement with the procedure and support. The removed copy had earlier introduction and unknown preparation. Prompts are unchanged.                                                                                                                |
| 4         | 97 → 95                       | Git at `advance-checkout` had the same duplicate judgments as Week 3. The duplicate guided SSH practice at `check-viewer-binding` had both judgments unknown. SSH now appears once for this operation under “Open the private viewer”, followed by OpenObserve under the operation wording. |
| 5         | 38 → 38                       | The debugger demonstration retains “Pause, inspect the caller and resume”. This replaces the redundant “Trace the demonstrated steps” row. Demonstrations do not create direct demands.                                                                                                     |
| 6, 7      | 33 → 33, 166 → 166            | No changes to findings or prompts.                                                                                                                                                                                                                                                          |
| 8         | 43 → 43                       | “Predict a separating input” moves to the first lab row because the lab annotation is visited before the exercise prompts. This display order establishes no precedence.                                                                                                                    |
| 9, 10, 11 | 29 → 29, 37 → 37, 12 → 12     | No changes to findings or prompts.                                                                                                                                                                                                                                                          |

The report derives activity and operation identifiers from their owners and uses one-based quiz check numbers.
These citation changes and the ordering of tied or unordered evidence do not change timing judgments.
