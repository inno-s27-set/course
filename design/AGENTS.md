# Editing course design

Use the [design index](README.md) to find existing material.
Keep the index current when adding or moving guides.
Use the [target competencies](competencies/README.md) and [decision on diagnosis and repair evaluation](course-decisions/cdr/evaluate-supplied-repairs.md) for curriculum priorities and the [earlier handoff](handoff.md) for open assessment questions.

## Where to add material

- Edit topic membership, concept and principle keys, titles, definitions and short examples in the [wiki](../wiki/CONTRIBUTING.md#writing-a-topic-article).
  Put reusable [worked investigations](../wiki/CONTRIBUTING.md#writing-a-worked-investigation) there too.
  Keep [teaching decisions](README.md#topics-and-teaching-plans) in the course.
  Follow the [concept](helpers/README.md#edit-a-concept) or [principle](helpers/README.md#edit-a-principle) guide before regenerating the registry and reviews.
- Edit target competencies in `competencies/cmp/<key>.ncl`.
  Regenerate the Markdown records, [SET expectations](curriculum/expectations.md) and [index table](competencies/README.md) before the registry and reviews.
- Edit course plans in `plans/plan/PLAN-NN/plan.ncl`, imported lecture schedules in `../lectures/lecture-NN/session.ncl` and lab schedules in `../labs/lab-NN/lab/lab.ncl` and individual budgets in the corresponding `exercise.ncl`.
  Use the two-digit week number for `NN`.
  Keep course-wide reviews, proficiency expectations and Software Project evidence in `curriculum/`.
  Keep grading rules and the individual exam in `assessment/`.
- Follow the [lab ownership rules](labs/README.md#ownership).
  Keep student guidance in each lab, shared contracts and instructor procedures in `design/labs/`, and renderers and their tests in `design/helpers/`.
- Put VM operations and environment requirements in `delivery/` and studies in `studies/<study-name>/`.
  Keep hypothetical inputs separate from observations and shared simulation code in `helpers/`.
- Keep course limits in [constraints](constraints/README.md) and uncertain premises in [assumptions](assumptions/README.md).
  Edit constraints in `constraints/con/<key>.ncl` and regenerate the pages and index.
  Link directly to individual records and keep the assumptions catalogue current.
- Edit pain points in `pain-points/pp/<key>.ncl` and regenerate the pages and index.
- Edit risks in `risks/risk/<key>.ncl` and regenerate the pages and ranked index.
- Edit threshold of success goals in `threshold-of-success/tos/<key>.ncl` and regenerate the pages and index.
- Follow the [decision guide](course-decisions/README.md) for course decisions and product ADR ownership.
- Edit tools and stack components in the [wiki](../wiki/CONTRIBUTING.md#writing-a-topic-article).
  Follow the [tool guide](helpers/README.md#edit-a-tool) to update the registry and reviews.
- Follow the guides for [problems](helpers/README.md#define-a-problem) and [exercises](helpers/README.md#schedule-an-exercise).
- Keep shared renderers, templates and tests in `helpers/`.
  See the [helpers guide](helpers/README.md) for evidence classifications, catalogue review and workload simulation.

## Mark examples

Write definitions, general rules and course decisions so they stand on their own.
When introducing a scenario, put the whole example in a separate Markdown blockquote beginning with `**Example.**`.
Return to ordinary prose when the general explanation resumes.

If the meaning depends on an application or pilot, name it in the label and explain unfamiliar terms on first use.

> **Example — Lecture Polls.**
> Ana and Ben vote A.
> Ana changes to B.
> Each voter’s latest choice counts, so A and B finish with one vote each.

Use a “Worked example” heading for longer walkthroughs.
An existing example heading is enough for the material it covers.

## Edit the sources

Edit authored Markdown directly.
The reviews below are generated.
Regenerate and commit every changed output alongside its inputs.

| Renderer                                                                             | Editable inputs relative to this directory                                                                                                                              | Generated outputs                                                                                                                     |
| ------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| [`render_constraint_records.py`](helpers/README.md#edit-a-constraint)                | `constraints/con/<key>.ncl`                                                                                                                                             | `constraints/con/<key>.md` and the topic index in `constraints/README.md`                                                             |
| [`render_competency_records.py`](helpers/README.md#edit-a-competency)                | `competencies/cmp/<key>.ncl`                                                                                                                                            | `competencies/cmp/<key>.md`, `curriculum/expectations.md` and the table in `competencies/README.md`                                   |
| [`render_pain_point_records.py`](helpers/README.md#edit-a-pain-point)                | `pain-points/pp/<key>.ncl`                                                                                                                                              | `pain-points/pp/<key>.md` and the table in `pain-points/README.md`                                                                    |
| [`render_risk_records.py`](helpers/README.md#edit-a-risk)                            | `risks/risk/<key>.ncl`                                                                                                                                                  | `risks/risk/<key>.md` and the table in `risks/README.md`                                                                              |
| [`render_tos_records.py`](helpers/README.md#edit-a-threshold-of-success-goal)        | `threshold-of-success/tos/<key>.ncl`                                                                                                                                    | `threshold-of-success/tos/<key>.md` and the table in `threshold-of-success/README.md`                                                 |
| [`render_decision_records.py`](helpers/README.md#edit-a-course-decision)             | `course-decisions/cdr/<key>.ncl`                                                                                                                                        | `course-decisions/cdr/<key>.md` and the table in `course-decisions/README.md`                                                         |
| [`render_registry.py`](helpers/README.md#shared-nickel-registry)                     | Wiki topics, worked examples, concepts, principles and tools marked for course use, competency records and indexes                                                      | `registry.ncl`, `registry-ids.ncl`                                                                                                    |
| [`render_lab_readmes.py`](labs/lifecycle.md#generate-and-stage-student-instructions) | Lab overviews, exercises, operation guidance and checkpoints                                                                                                            | Lab and exercise `README.md` and `TA.md` files                                                                                        |
| `render_scope.py`                                                                    | `curriculum/knowledge.ncl` and course concepts and principles in the wiki                                                                                               | `curriculum/knowledge.md`                                                                                                             |
| `render_scope.py`                                                                    | `plans/plan/PLAN-NN/plan.ncl`, `curriculum/scope-intro.template.md`, wiki article membership and readings and linked catalogue titles, local problems and lab schedules | `views/schedule.md`, `views/progression.md`, `curriculum/scope.md`, `curriculum/topic-coverage.md`, `curriculum/progression.md`, `plans/README.md`, `plans/plan/PLAN-NN/{README,activities,evidence}.md` |
| `render_prerequisites.py`                                                            | Weekly teaching and check links, lab schedules and exercise requirements                                                                                                | `curriculum/prerequisites.md`                                                                                                         |
| [`export_explorer.py`](helpers/README.md#export-the-public-curriculum-dataset)          | Public export contract, catalogue, competencies, weekly plans, prerequisites and check classifications                                                                 | `helpers/explorer/dataset.ts`                                                                                                         |
| `render_preparation.py`                                                              | Weekly plans, prerequisites, teaching evidence and quiz specifications                                                                                                  | `views/preparation.md`                                                                                                                |
| `render_assessment.py`                                                               | Weekly plans, quiz specifications, knowledge expectations, competency records and check classifications                                                                 | `views/assessment.md`                                                                                                                 |
| `render_workload.py`                                                                 | Weekly plans, exercise budgets, shared lab routine, time constraints and TA workload scenarios                                                                          | `views/workload.md`                                                                                                                   |
| [`render_coverage.py`](helpers/README.md#review-preparation-before-use)              | Weekly plans, imported teaching evidence, quiz specifications and catalogue records                                                                                     | `coverage.md`                                                                                                                         |
| [`render_revision.py`](helpers/README.md#review-preparation-before-use)              | Weekly plans, imported teaching evidence, quiz specifications and catalogue records                                                                                     | `revision.md`                                                                                                                         |
| `render_readiness.py`                                                                | Plans, optional weekly `review.ncl`, check classifications and software brief inputs                                                                                    | `plans/review.md`, `views/readiness.md`                                                                                               |
| `render_briefs.py`                                                                   | Weekly plans, scheduled exercises and their requirements                                                                                                                | `plans/plan/PLAN-NN/brief.md`                                                                                                         |
| `render_tools.py`                                                                    | `plans/plan/PLAN-NN/plan.ncl`, `curriculum/competencies.ncl`, activity operations and wiki tools                                                                        | `curriculum/tools.md`, `views/tools.md`                                                                                               |
| `render_competencies.py`                                                             | `plans/plan/PLAN-NN/plan.ncl`, `curriculum/competencies.ncl`, `competencies/cmp/<key>.ncl`, `helpers/review.template.html`                                              | `curriculum/competencies.html`                                                                                                        |

Keep each plan ID tied to its week.
Change teaching order by editing the content of the affected plans.
Each plan with a scheduled lab or defense needs a matching target in `competencies.ncl`, such as `key = "count"` and `targets.count`.
Schedule prerequisites first.
Define course-wide proficiency expectations in the competency records.
Declare learning prerequisites in `requires` on every [operation](helpers/README.md#activity-operations), using `{}` for none.
Use `introduces.knowledge` for a staff demonstration or student discovery.
Group knowledge by `recognize`, `recall`, `explain` or `apply` under `requires` for prerequisites, `practises` for student attempts and `assesses` for judged responses.
Use exact levels only for a supported performance and `practises = {}` for supporting actions.
Derive checkpoint targets from the solution operations.
Declare weekly assumptions and intended outcomes in the [plan](helpers/README.md#weekly-intent).
Derive evidence of practice and checks from the schedule.
Give each activity and check a unique ID within the plan and classify each check by ID in `competencies.ncl`.
Count each activity's minutes once and keep pilot totals aligned with the weekly schedule.

When [passing rules](assessment/assessment.md#passing-criteria), the [exam](assessment/exam.md) or [TA grading guide](assessment/grading.md) change, review the evidence mappings, gap explanations, HTML template and test expectations together.

## Validate from the repository root

Instructors author and validate weekly plans with the [private labs checkout](labs/lifecycle.md#instructor-checkout) and the private lectures checkout (`git submodule update --init --checkout -- lectures`, see [CDR:private-lectures-repository](course-decisions/cdr/private-lectures-repository.md)) at the revisions pinned by the course.
Plan records may import lab and exercise definitions directly.
Coverage and revision also require the private quiz specifications from `git submodule update --init --checkout -- assessment`.
Students read the generated pages without those checkouts.

Use the uv-managed Python 3.13 environment (`uv sync` at the repository root; Nickel evaluation comes from py-nickel).
Run all renderers after changing shared inputs.
Review the generated diffs, then run the drift checks and tests.

```sh
uv run python -B wiki/build.py --check
uv run python -B design/helpers/plans.py
uv run python -B design/helpers/render/render_constraint_records.py
uv run python -B design/helpers/render/render_competency_records.py
uv run python -B design/helpers/render/render_pain_point_records.py
uv run python -B design/helpers/render/render_risk_records.py
uv run python -B design/helpers/render/render_tos_records.py
uv run python -B design/helpers/render/render_decision_records.py
uv run python -B design/helpers/render/render_registry.py
uv run python -B design/helpers/render/render_scope.py
uv run python -B design/helpers/render/render_prerequisites.py
uv run python -B design/helpers/render/render_preparation.py
uv run python -B design/helpers/export_explorer.py
uv run python -B design/helpers/render/render_assessment.py
uv run python -B design/helpers/render/render_workload.py
uv run python -B design/helpers/render/render_coverage.py
uv run python -B design/helpers/render/render_revision.py
uv run python -B design/helpers/render/render_competencies.py
uv run python -B design/helpers/render/render_tools.py
uv run python -B design/helpers/render/render_briefs.py
uv run python -B design/helpers/render/render_readiness.py
uv run python -B design/helpers/render/render_constraint_records.py --check
uv run python -B design/helpers/render/render_competency_records.py --check
uv run python -B design/helpers/render/render_pain_point_records.py --check
uv run python -B design/helpers/render/render_risk_records.py --check
uv run python -B design/helpers/render/render_tos_records.py --check
uv run python -B design/helpers/render/render_decision_records.py --check
uv run python -B design/helpers/render/render_registry.py --check
uv run python -B design/helpers/render/render_scope.py --check
uv run python -B design/helpers/render/render_prerequisites.py --check
uv run python -B design/helpers/render/render_preparation.py --check
uv run python -B design/helpers/export_explorer.py --check
uv run python -B design/helpers/render/render_assessment.py --check
uv run python -B design/helpers/render/render_workload.py --check
uv run python -B design/helpers/render/render_coverage.py --check
uv run python -B design/helpers/render/render_revision.py --check
uv run python -B design/helpers/render/render_competencies.py --check
uv run python -B design/helpers/render/render_tools.py --check
uv run python -B design/helpers/render/render_briefs.py --check
uv run python -B design/helpers/render/render_readiness.py --check
uv run pytest
for lab in labs/lab-?? design/helpers/fixtures/lab-07; do
  uv run python -B design/helpers/render/render_lab_readmes.py "$lab" --check || break
done
```

After a move, search the repository for the old path and filename.
Check incoming links and resolve outgoing links and heading anchors from each document's new location, including generated Markdown and HTML.
Keep lab-specific TA guidance in the private exercises and the shared routine in the private labs README.
Resolve links embedded in pilot data or renderer text relative to the plan’s generated README.
Fix links at the source and regenerate.
