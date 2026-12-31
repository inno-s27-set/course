# Generate and check design reviews

Write each complete sentence on its own line in Markdown prose, including prose in Nickel strings.
Use a multiline string when a field contains several sentences.
The weekly review, brief and curriculum renderers use Nix to run the same pinned formatters as `nix fmt`.
They format temporary copies before writing or checking the results, so `--check` leaves the checkout untouched.

Generated files name their editable sources relative to the course repository root.
For a path such as `design/plans/plan/PLAN-*/plan.ncl`, choose the directory for the week you want to change.
Run the named renderer from `design/helpers/` with the repository root as your working directory, or use `wiki/build.py` for wiki pages and the wiki registry.
For exercise READMEs, [pass the lab checkout](../labs/lifecycle.md#generate-and-stage-student-instructions) to the renderer.

Run all helper tests from the repository root with `uv run pytest design/helpers/tests`.

With the private assessment submodule initialized, run `uv run python -B design/helpers/render/render_quizzes.py` to regenerate the weekly quiz pages beside their sources in `assessment/quizzes/quiz/`.
Add `--check` to verify those pages without writing them.
The [quiz contract](../assessment/quiz.ncl) defines the fields for each question.

<h2>Table of contents</h2>

- [Maintain the student handbook](#maintain-the-student-handbook)
- [Edit a concept](#edit-a-concept)
- [Edit a principle](#edit-a-principle)
- [Edit a competency](#edit-a-competency)
- [Edit a tool](#edit-a-tool)
- [Shared Nickel registry](#shared-nickel-registry)
  - [Reference format](#reference-format)
- [Define a problem](#define-a-problem)
- [Edit a teaching plan](#edit-a-teaching-plan)
  - [Weekly intent](#weekly-intent)
  - [Detailed lab plans](#detailed-lab-plans)
  - [Scheduling activities](#scheduling-activities)
  - [Activity operations](#activity-operations)
  - [Schedule an exercise](#schedule-an-exercise)
    - [Worked example — Compare two repairs](#worked-example--compare-two-repairs)
    - [Check a schedule](#check-a-schedule)
  - [Granular teaching links](#granular-teaching-links)
- [Weekly planning review](#weekly-planning-review)
  - [Review the two pilots together](#review-the-two-pilots-together)
  - [Record a judgment or rehearsal](#record-a-judgment-or-rehearsal)
- [Export the public curriculum dataset](#export-the-public-curriculum-dataset)
- [Build the offline explorer](#build-the-offline-explorer)
- [Compare course evidence](#compare-course-evidence)
- [Review preparation before use](#review-preparation-before-use)
- [Review topic coverage by week](#review-topic-coverage-by-week)
  - [Mapping changes from design guides](#mapping-changes-from-design-guides)
  - [Trace coverage across plans](#trace-coverage-across-plans)
  - [Trace exercise prerequisites](#trace-exercise-prerequisites)
- [Review planned tool exposure](#review-planned-tool-exposure)
- [Review exit competencies](#review-exit-competencies)
- [TA workload](#ta-workload)

## Maintain the student handbook

- Put recurring student instructions in the [handbook](../../students/README.md).
  Lab authors keep runnable steps, checkpoints and report templates in the published lab.
  Put reusable technical explanations and troubleshooting in the [wiki](../../wiki/README.md).
- Assessment authors maintain confirmed rules in the [assessment policy](../assessment/assessment.md) or their shared policy records.
  Link to or render those values in the handbook.
  Keep proposals, teaching rationale and staff procedures in design.
  Moodle owns official dates and grades.
- For generated views, edit the shared sources or renderer named in the generated file.
  Regenerate affected pages and run the renderer’s checks.
- When moving instructions, replace the old text with a link and update inbound links, fragments, generated navigation and checks in the same change.
  Update the [student FAQ](../../students/faq.md) to point straight to the new section and keep the question heading stable for incoming links.
  Check links from pinned repositories too.
  Leave a forwarding link under the old heading if a reader still depends on it.
  Follow the student route from the course README without private checkouts or JavaScript.

### Verify student routes before publication

Start at the [course README](../../README.md) and open the student handbook.
Check these paths with JavaScript disabled using only the public files.
The [route tests](tests/test_student_routes.py) follow the same links and check incoming staff and pinned references.

| Starting point                   | Destination                                                                                                                                         |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Start here                       | [Before class](../../students/setup.md#before-class)                                                                                                |
| FAQ about an absent partner      | [Replacement review](../../students/labs.md#when-a-partner-is-absent-or-still-working)                                                              |
| FAQ about a correction or outage | [Retry](../../students/submissions.md#fix-a-problem-and-try-again) or [outage steps](../../students/submissions.md#if-the-site-or-checker-is-down)  |
| FAQ about a missed week          | [Roadmap](../../students/schedule.md) then [Week 3 self-check](../../students/views/weeks.md#week-3)                                                |
| FAQ about session 4              | [Week 3 revision](../../students/revision.md#week-3)                                                                                                |
| FAQ about passing checks         | [Shipping case](../../students/practice.md#which-shipping-repair-would-you-defend) and [live defense](../../students/exam.md#defend-a-changed-case) |

Run the [regeneration and drift checks](../AGENTS.md#validate-from-the-repository-root) from the pinned instructor checkout.
Use `render_scope.py` for the roadmap and lookup guides, `render_revision.py` for revision and `render_workload.py` for time estimates.
[Export both datasets](#export-the-public-curriculum-dataset) and [rebuild both explorers](#build-the-offline-explorer).
Run `uv run pytest` and `npm --prefix design/helpers/explorer test` after regeneration.
Compare all eleven weeks and the named volume, Docker reuse and two-cause diagnosis searches with Markdown.
The [publication test](tests/test_public_views.py) injects marked private fields and checks rendered pages and embedded data.
Review prose manually too, since the tests cannot recognize every sensitive detail in a public field.
A standalone download supports offline searches with JavaScript enabled.
Opening linked files requires the matching checkout and Moodle still requires a connection.

## Edit a concept

Reuse a [wiki term](../../wiki/README.md#concepts) or [write a topic article](../../wiki/CONTRIBUTING.md#writing-a-topic-article).
Use the concept key as the field name and supply its kind, title and definition.
Keep the example understandable without course files.
Set `course-term = true` when students need the distinction for an outcome and can reuse it in a changed case.
Choose a key unique among course terms of the same kind.
The flat course binding uses the same path-based ID as the wiki.
Keep adoption status and [teaching decisions](../README.md#topics-and-teaching-plans) in the course.
Check [shared membership](../../wiki/CONTRIBUTING.md#writing-a-topic-article) when moving a term between articles.

Run `uv run python -B wiki/build.py` and `uv run python -B wiki/build.py --check` before regenerating the [registry](#shared-nickel-registry) and [design reviews](../AGENTS.md#validate-from-the-repository-root).

Trace the wiki ID through [topic coverage](../views/explorer.html) and [exercise prerequisites](../views/preparation.md).
Follow the activity to the lecture or lab and the check to its assessment.
An entry requirement or an `assume` operation expects prior knowledge.
Look for an earlier introduction or practice activity to see where students learn it.

## Edit a principle

Use a [wiki principle](../../wiki/README.md#principles) for a rule students can use to predict a result in a new case.
State the conditions, give a prediction and change one condition to show where the rule stops applying.
Link the concepts it relies on through `related`.
Publish reusable [worked investigations](../../wiki/CONTRIBUTING.md#writing-a-worked-investigation) in the wiki.

Set `kind = "principle"` and `course-term = true` in the article.
Choose a key unique among course principles and follow the [same generation steps as for concepts](#edit-a-concept).
The course binding `r.principles.latest-accepted-update.id` resolves to `PRIN@TOPIC:database//latest-accepted-update`.

## Edit an assumption

Create one [Nickel source](../assumptions/asm/prior-tool-experience.ncl) per claim in `assumptions/asm/<key>.ncl`.
Use the kebab-case filename stem as `key` and apply the [contract](../assumptions/assumption.ncl).
Write links relative to the adjacent Markdown page.
Update the evidence and status together, then regenerate the pages and [index](../assumptions/README.md#index).

```sh
uv run python -B design/helpers/render/render_assumption_records.py
uv run python -B design/helpers/render/render_assumption_records.py --check
uv run pytest design/helpers/tests/test_assumption_records.py
```

## Edit a constraint

Edit one [Nickel source](../constraints/con/entry-skills.ncl) per constraint in `constraints/con/<key>.ncl`.
Use a stable slug such as `key = "entry-skills"` to derive `CON:entry-skills`.
Each record applies the [contract](../constraints/constraint.ncl), which documents each field and requires a topic, status and Markdown body.
To look up a field from the course root, run `nickel query --field origin design/constraints/con/investigation-time.ncl`.
Active records also need an origin of `given` or `derived`.
Write links relative to the adjacent Markdown page.
The renderer checks IDs, filenames and local constraint links and groups the [index](../constraints/README.md) by topic.

```sh
uv run python -B design/helpers/render/render_constraint_records.py
uv run python -B design/helpers/render/render_constraint_records.py --check
uv run pytest design/helpers/tests/test_constraint_records.py
```

## Edit a competency

Edit one [Nickel source](../competencies/cmp/reproduce-discrepancy.ncl) per competency in `competencies/cmp/<key>.ncl`.
Declare `key = "reproduce-discrepancy"` in the record to derive `CMP:reproduce-discrepancy`.
The renderer checks that the key matches the filename stem and the ID suffix, and that both fields are unique.
Each record applies the [shared contract](../competencies/competency.ncl), which documents and validates its fields.
Explain why the capability matters in `rationale` immediately after the description.
Keep [practice examples](../curriculum/competency-practice.md), [permitted support](../delivery/independent-work.md#support-by-competency) and [exam coverage and evidence limits](../assessment/competency-evidence.md) in their respective guides.
Record prerequisites on the operations that need them.
Write Markdown links relative to the generated page beside the source.
When a link names a competency by ID, match the destination filename to the ID suffix.

Use [diagnosis](../competencies/cmp/diagnose-discrepancy.ncl) as an example of `indicators`.
Use `description` to summarize the capability.
Judge each indicator separately and leave unobserved actions unclassified.
Every competency requires a nonempty `indicators` record.
Use a local lowercase kebab-case key as each indicator’s field name.
List each key once in `indicators-order` to set the order on the competency page and in the expectations table.
Omit the array for alphabetical order.
Keep the key stable when rewording actions.
Other CMPs may reuse it.
Give each indicator a distinct short `action` within its competency.
Write a different `performance` for each level while keeping the decision the same.

- **Basic** (`levels.basic`).
  Specify the guidance for a familiar task and what the student explains.
- **Intermediate** (`levels.intermediate`).
  Change the case and say what the student independently chooses and justifies.
- **Advanced** (`levels.advanced`).
  Introduce ambiguity or an unfamiliar case and describe how the student adapts the method and explains its limits.

Select an indicator or level through the [registry](../registry.ncl).
Pass the level record in plans and operations and use its `id` for identity comparisons.
The contract derives both IDs from the competency ID and local keys.
Changing a key changes the reference, while editing prose or display order preserves it.

> **Example — Stored state.**
> With `r` bound to the registry, bind `rows` to `r.competencies.inspect-stored-state.indicators.compare-rows`.
> `rows.id` yields `IND@CMP:inspect-stored-state//compare-rows`.
> `rows.levels.intermediate.id` yields `LVL@CMP:inspect-stored-state//compare-rows/intermediate`.

In each level, write `performance` to state the conditions, any supplied help and what the student does.
Use `evidence` to name the work an instructor can inspect at that level.
Keep actual prompts and hints in the exercise or assessment guidance.

Declare `tools` separately on Basic, Intermediate and Advanced.
Include every interface the student must operate or whose specific output they must understand.
All entries apply together.
Use `tools = []` when the work requires no tool knowledge, including reasoning over supplied values.
Describe distinct client procedures in separate indicators.
Bind `topics` directly from the wiki so the course registry can be rebuilt from these records.
The [catalogue contracts](../catalog-contracts.ncl) have no dependency on the generated course index.
Exports contain canonical IDs and reject duplicates after resolving references.

> **Example — Activating a shell.**
> Start [the source](../competencies/cmp/run-known-revision.ncl) with `let topics = (import "../../../wiki/registry.ncl").topics in`.
> The student runs `nix develop` and checks command lookup in the current session.
> Declare `tools = [topics.shell.tools.terminal-and-shell, topics.devshell.tools.nix]` on that level.

> **Example — Diagnosis.**
> At Basic, the prompt supplies a stored vote lookup.
> Inspect the student's predictions for each cause and the reasons for them.
> At Intermediate, the student chooses where to inspect a changed case.
> Look for the chosen inspection point, distinct predictions and the observed result.

### Record proposed SET expectations

Add `expectations` to each indicator beside `levels`.
Use `"basic"`, `"intermediate"` or `"advanced"` for a level.
Use `"pending"` for any judgment that instructors have yet to make.

- `entry` tells instructors what they can assume before teaching starts.
  Use `"none-required"` when no prior proficiency is assumed.
- `minimum` proposes the lowest acceptable performance for passing.
  Use `"no-minimum"` when students practise the action without a separate passing requirement.
- `target` guides regular instruction and practice.
  When both levels are known, the target must equal or exceed the minimum.

Entry describes a starting assumption, so it does not constrain the passing threshold.
Keep these course judgments separate from observations about individual students.
Only [assessment policy](../assessment/assessment.md#passing-criteria) determines the consequences for passing.

> **Example — Diagnosis.**
> `expectations = { entry = "none-required", minimum = "basic", target = "intermediate" },` Students can meet the proposed minimum by interpreting a supplied lookup.
> Practise choosing the observation independently.
> For the mechanism, set both minimum and target to `"intermediate"`.
> Students must independently explain why one case fails and a similar case succeeds.

The registry and explorer check the generated pages, [SET overview](../curriculum/expectations.md) and index table against the Nickel sources before using them.

From the course root, run the following commands.

```sh
uv run python -B design/helpers/render/render_competency_records.py
uv run python -B design/helpers/render/render_competency_records.py --check
uv run pytest design/helpers/tests/test_competency_records.py
```

The renderer updates the SET overview, each competency page and only the marked table in the [index](../competencies/README.md).
Commit those outputs with the specs and regenerate the [registry](#shared-nickel-registry) and [design reviews](../AGENTS.md#validate-from-the-repository-root).
Edit weekly mappings and evidence gaps in [competencies.ncl](../curriculum/competencies.ncl).
The file imports the [registry](../registry.ncl) and binds `cmp` to the competencies.

## Edit a pain point

Create or update `design/pain-points/pp/<key>.ncl` using the [pain point contract](../pain-points/pain-point.ncl).
For example, [setup-delays.ncl](../pain-points/pp/setup-delays.ncl) uses `key = "setup-delays"` to derive `PP:setup-delays`.
Keep the key stable when correcting an account.
Describe the affected group and activity in `observation` and use `context` for the short index label.
Record the evidence date, location within the source and limitations in `source`.
Keep shared evidence notes and the risk review outside the generated index markers in the [guide](../pain-points/README.md).

```sh
uv run python -B design/helpers/render/render_pain_point_records.py
uv run python -B design/helpers/render/render_pain_point_records.py --check
uv run pytest design/helpers/tests/test_pain_point_records.py
```

## Edit a threshold of success goal

Follow the [goal guide](../threshold-of-success/README.md) and [Nickel contract](../threshold-of-success/tos.ncl).
Use the same key for the filename, the `key` field and the suffix of the ID, as in [cohort-attainment.ncl](../threshold-of-success/tos/cohort-attainment.ncl) and `TOS:cohort-attainment`.
Write links relative to the generated page beside the source.
Keep iteration-wide review guidance outside the generated index markers.

```sh
uv run python -B design/helpers/render/render_tos_records.py
uv run python -B design/helpers/render/render_tos_records.py --check
uv run pytest design/helpers/tests/test_tos_records.py
```

## Edit a risk

Follow the [risk guide](../risks/README.md) and edit `risks/risk/<key>.ncl`.
For example, [ai-dependency.ncl](../risks/risk/ai-dependency.ncl) uses `key = "ai-dependency"` to derive `RISK:ai-dependency`.
Apply the [risk contract](../risks/risk.ncl) with `| (import "../risk.ncl")`.
Write links relative to the adjacent Markdown page.
The renderer calculates exposure from the ratings and updates the marked index table.
Update the [coverage map](../risks/README.md#coverage) by hand when sources or design choices change.
The renderer checks links to risk pages there and flags mismatched risk IDs.

Run these commands from the course root and commit the generated pages and index with their sources.

```sh
uv run python -B design/helpers/render/render_risk_records.py
uv run python -B design/helpers/render/render_risk_records.py --check
uv run pytest design/helpers/tests/test_risk_records.py
```

## Edit a course decision

Follow the [decision guide](../course-decisions/README.md) and edit one source in `course-decisions/cdr/<key>.ncl`.
For example, [live-defense.ncl](../course-decisions/cdr/live-defense.ncl) uses `key = "live-defense"` to derive `CDR:live-defense`.
Apply the [decision contract](../course-decisions/decision.ncl) with `| (import "../decision.ncl")` on each record.
Keep the index status short and put dates and supporting links in the introduction.
Write section links relative to the adjacent Markdown page.

Run these commands from the course root and commit the generated pages and index with their sources.

```sh
uv run python -B design/helpers/render/render_decision_records.py
uv run python -B design/helpers/render/render_decision_records.py --check
uv run pytest design/helpers/tests/test_decision_records.py
```

## Edit a tool

Define the tool or stack component in the relevant [wiki article](../../wiki/CONTRIBUTING.md#writing-a-topic-article).
Set `kind = "tool"` and `course-term = true`.
Use a unique field name under `tools` and supply the kind, title and definition.
Rebuild the wiki with `uv run python -B wiki/build.py`, then regenerate the [registry](#shared-nickel-registry) and [design reviews](../AGENTS.md#validate-from-the-repository-root).
Declare all tools needed together on each [exact level](#edit-a-competency).
Keep setup and conditional availability in the exercise or delivery instructions.
A deployed service alone earns no practice credit.
Draft exercises without activities leave tool coverage unknown.

## Shared Nickel registry

Instructors need the course checkout and the private repository pinned at `labs/`.
For a fresh instructor checkout, run `git submodule update --init --checkout -- labs` from the course root before editing or validating plans or generating weekly reports.
For a single lab’s [student instructions](../labs/lifecycle.md#generate-and-stage-student-instructions), pass its directory under `labs/`.
Use the course revision and its lab pin together to reproduce a build.
Relative imports need no reverse submodule or separate registry release.
Students can read generated instructions without Nickel or the course checkout.

[The registry](../registry.ncl) exposes `topics`, `examples`, `concepts`, `principles`, `tools` and `competencies`.
The same renderer generates the [ID index](../registry-ids.ncl) used by operation contracts.
This lets Nickel reject unknown references without importing competency records back into their own contracts.
Competency indicators validate tools directly against wiki entries marked for course use so the registry can be rebuilt even when the ID index is stale.
All bindings expose records.
Pass the registry record wherever the field accepts one.
This keeps its kind, title and other metadata available to the code that receives it.
The [reference contracts](../catalog-contracts.ncl) use the record’s [entity type](../model.md#entity-types-and-identity) to validate its ID, key and applicable domain kind.
The [course contracts](../contracts.ncl) look up the canonical definition by type and check the full ID against both the registry and its index.
For an indicator level, the ID supplies the competency, indicator and level names.
Select `.id` for identity comparisons, string keys and fields that still require an ID.
Use `.title` for a display label.

> **Example.**
> In a plan’s assumed inputs, write `tools = [r.tools.docker-compose]`.
> After validation, `(std.array.at 0 plan.inputs.assumed.tools).title` is still `"Docker Compose"`.
> The exported array contains `"TOOL@TOPIC:containers/storage//docker-compose"`.

The [shared contracts](../contracts.ncl) validate record kinds and registered IDs and compare references by ID wherever targets must be unique.
Plan inputs and outcomes, operation targets and competency tools keep their metadata throughout validation.
The [export helper](plans.py) runs a [Nickel projection](export.ncl) before JSON serialization.
Only relationships marked by `export-id` become IDs.
Registry definitions remain records.
When adding a relationship, preserve the record through validation and select the fields each consumer needs before serialization.
An explorer edge can use the ID alone, while a rendered link needs a label and destination.
Topics and worked examples use the same [path-based bindings](../../wiki/CONTRIBUTING.md#writing-a-topic-article) as the wiki.
List the records in the optional `readings` array in the order they should appear on the weekly plan.
Each link exports only the canonical ID, title and wiki page.

> **Example.**
> With `r` bound to the registry, add `readings = [r.topics."containers/storage", r.examples.data-loss-after-redeployment]` to a plan.

Use lowercase kebab-case for Nickel field names and local keys.
Keep uppercase ID prefixes such as `CMP`, `LAB` and `EX` in full references.
Give each concept, principle, tool and competency a unique `key` within its catalog.
Set it in the wiki article for concepts, principles and tools and in the course Nickel source for competencies.
Competency filenames use the key.
The generated heading and catalog link show the full ID.
For example, `r.competencies.reproduce-discrepancy.id` resolves to `"CMP:reproduce-discrepancy"`.
Keep the key and ID when editing a display title.

> **Example — Lecture Polls.**
> [Lecture 7](../../lectures/lecture-07/lecture.ncl) imports `../../design/registry.ncl`.
> A lab at `labs/lab-07/lab/lab.ncl` gets the same `CONCEPT@TOPIC:database//composite-key` with this expression.
>
> ```nickel
> let r = import "../../../design/registry.ncl" in
> r.concepts.composite-key.id
> ```

From the course root, regenerate before building lectures or plans.
Commit the generated file with the catalog changes.
The check compares the registry with the indexed records without writing files.

```sh
uv run python -B design/helpers/render/render_registry.py
uv run python -B design/helpers/render/render_registry.py --check
uv run pytest design/helpers/tests/test_registry.py
```

In Lab 1 exercise 1, Go to Definition on `r.concepts.shell-session` opens the declaration in [shell.ncl](../../wiki/shell.ncl).
With nls 1.16, the term itself shows `Dyn` on hover.
Hover over `definition` in `r.concepts.shell-session.definition` to see the field contract and documentation.
The renderer merges a topic's fields directly when every entry in that group is a course term.
Mixed groups keep explicit aliases to filter out other entries, so navigation can stop in the generated registry.
Run `uv run pytest design/helpers/tests/test_navigation.py` with `nls` on PATH and the labs checkout initialized to check navigation and field hovers.

### Reference format

Declare each identity once in the source that owns it.
Use the [registry record](#shared-nickel-registry) for relationships, the evaluated `.id` for global identity and the local `.key` for lookups within a parent.
Array position never determines identity.

| Source               | What to author                                                           | What Nickel supplies                                                                                                  |
| -------------------- | ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| Design catalogues    | A stable filename stem in `key`                                          | The contract prefixes it with `ASM:`, `CON:`, `CMP:`, `PP:`, `RISK:`, `TOS:` or `CDR:`                                |
| Wiki                 | The standalone topic ID, then a field name and kind per term             | The term key and its `CONCEPT`, `PRIN` or `TOOL` ID within the topic. Worked example IDs come from the manifest path. |
| Labs                 | A `lab-NN` directory and an `EX-NN` field per exercise                   | The lab ID, scheduled exercise key and ID, and qualified IDs for activities, operations and exercise questions        |
| Lectures             | A plan scope per detailed session, local activity IDs and operation keys | Qualified operation IDs. Slides keep their own IDs or use the slide names in the material.                            |
| Plans and assessment | Exercise and quiz question IDs                                           | Check keys belong to their exercise or quiz.                                                                          |

Lab and topic IDs identify independently imported records.
Keep local activity, operation and check keys stable when a title or presentation order changes.
Existing references, quiz filenames and records without IDs need no extra identity fields.

A reference to an entity that has an owning namespace and a local key always leads with the entity type.
A composite reference joins the type to its namespace with `@` and separates segments with `//`.
A single `/` occurs only inside a segment value, such as a topic path, so split on `//` first.
Give a segment a `ROLE:` tag only when its value does not already carry its type and its role is not fixed by the leading type.

```text
CHECK@LAB-07//EX-02//filter-demo
OP@LAB-07//EX-02//ACT:inspect//adapt-lookup
CONCEPT@TOPIC:containers/storage//bind-mount
TOOL@TOPIC:shell//ripgrep
```

A lone segment is a complete reference without `@`, because its tag already leads: `TOPIC:shell` and `TOPIC:containers/storage`.
Use the defining topic in a term reference; membership in another topic is a relation, not another identity for the term.
Competencies use `CMP:<key>`, such as `CMP:evaluate-repairs`.
Weekly plans retain numbered IDs such as `PLAN-07`.
Operation references use the parent key and the local operation key.

## Define a problem

Describe the situation where it motivates a decision, explanation or investigation.
Use the narrowest scope that fits, from an activity or exercise to a session or weekly plan.
Keep the task, hints and solution outside the problem.
Leave the cause open when several explanations fit.
Use a Nickel import if two activities need exactly the same observations.

> **Example — Lecture Polls.**
> The [storage demonstration](../../lectures/lecture-03/session.ncl) introduces the distinction between restart and replacement.
>
> ```nickel
> let contracts = import "../../design/contracts.ncl" in
> {
>   problem | contracts.problem = {
>     context = "A student saves a vote before a deployment.",
>     observed = "The vote survives a restart but disappears after container replacement.",
>     expected = "The student should still be able to retrieve the vote.",
>     stakes = "A routine deployment can erase customer work.",
>   },
> }
> ```

The [contract](../contracts.ncl) adds `kind = 'Problem` on export.
The lab exercise and lecture activity contracts apply it to the optional `problem` field automatically.
For a different field in an open record, apply `contracts.problem` explicitly.

Run `uv run python -B design/helpers/problems.py` from the course root to list cases as JSON.
It walks weekly plans, lecture sessions and materials, lab schedules and every exercise file, including unscheduled drafts.
It groups identical records and lists every source and field path, including uses through imports.
Array indices start at zero.
The command reads the working tree.
Initialize the [labs checkout](../labs/lifecycle.md#instructor-checkout) before running this command.
Pass additional exportable Nickel files as arguments to include standalone cases.
Only values present in evaluated data are visible.

## Edit a teaching plan

See the [relationship reference](../model.md#relationship-reference) for the fields that connect plans to catalogue records.

Instructors author plans with the [private labs checkout](../labs/lifecycle.md#instructor-checkout) at the revision pinned by the course.
Import the lab once and read its exercise records by ID, as in [PLAN-07](../plans/plan/PLAN-07/plan.ncl).
Open the [register](../plans/README.md) and follow the source link for a plan.
Run `render_scope.py` to rebuild the [course schedule](../views/schedule.md) and each weekly overview, [activity schedule](../plans/plan/PLAN-03/activities.md) and [evidence review](../plans/plan/PLAN-03/evidence.md).
The same command regenerates the [student roadmap](../../students/schedule.md) and [weekly catch-up guide](../../students/views/weeks.md).
It also builds [skills](../../students/views/skills.md) and [knowledge](../../students/views/knowledge.md) from the competency records, knowledge decisions and scheduled practice.
Match practice to the exact level or action and show guided and independent opportunities separately.
Keep staff demonstrations, assessment prompts and proposed pass rules out of practice evidence.
It also joins [topics](../../students/views/topics.md) and [tools](../../students/views/tools.md) to scheduled operations and wiki entries.
Use student-facing language in operation actions and keep the procedure headings in `student_lookup.py` aligned with the wiki.
Run it with `--check` to detect drift in all six pages.
Keep the first line of each expected outcome and the motivating problem suitable for students.
The guide uses direct prerequisites, public exercise titles, expected behavior and wiki terms.
Check for private content before publishing.
Add links to verified releases only when available.
Keep setup and verification in the [implementation brief](../plans/plan/PLAN-03/brief.md) generated by `render_briefs.py`.
Link to checkpoint prompts on the activity page and keep solutions and TA procedures in the private checkout.

Weeks 1–10 import `lab` from `labs/lab-NN/lab/lab.ncl`.
The loader derives `LAB-NN` from the imported directory and checks that it matches the week.
Edit the shared `intro`, setup instructions and exercise imports there.
The recommended order follows ascending exercise IDs.
Edit each budget in its exercise.
Weeks 1–10 import their lecture from `lectures/lecture-NN/session.ncl`.
For a [summary](../../lectures/lecture-01/session.ncl), give the focus and budget and omit `activities` until individual steps are planned.
Edit timing, activity order, roles and prerequisites in the [Week 3](../../lectures/lecture-03/session.ncl) and [Week 7](../../lectures/lecture-07/session.ncl) sessions.
Select indicator levels for each lecture operation in `session.ncl`.
Use direct registry references in operations and let the export helper select their IDs.

In a lecture session, define each slide as a field of `slide-by-id` under `contracts.slide-definitions`.
The field name supplies the slide ID.
Use an empty record for a slide without metadata.
Put `slide-order` immediately above the record and list every key exactly once in presentation order.
Mark both fields `not_exported` and export `slides = contracts.ordered slide-order slide-by-id`.
Access teaching metadata directly, as in `session.slide-by-id.trace-link.teaching` for [Lecture 02](../../lectures/lecture-02/session.ncl).
Lecture 07 derives its sequence from the material’s sections in activity order.

Only exercises and individual quiz questions define checks.
Write exercise questions in the checkpoint in `exercise.ncl`.
Keep quiz questions in the private `assessment/quizzes/quiz/QUIZ-NN.ncl` record.
The plan schedules that quiz once with `quiz = "QUIZ-NN"`.
Use `checks` and list every local key once in `checks-order`.
Apply the [quiz contract](../assessment/quiz.ncl) to the whole source to derive the quiz format, guidance and scoped IDs.
Keep the source week in `week`, the Bloom level in `level` and the broad competency reference in `competency`.
Pass the registry record so the contract can validate the competency and the renderer can check eligibility against the teaching week.

> **Example.**
> In the fourth question of QUIZ-02, set `competency = r.competencies.prepare-change`.
> The validated record retains its title and the export helper supplies `"CMP:prepare-change"`.

Describe the demand, scope and available help in `sampling`.
For each quiz operation, omit `tools` and [group knowledge by action](#activity-operations) separately in `requires` and `assesses`.
Use `levels` for exact indicator levels.
The sampling label cannot supply a missing knowledge action.
Compare the prompt, help and expected response with the level’s evidence.
Reading supplied output cannot establish that the student collected it or operated the interface.
When no target fits, write `assesses = {}` with a private `review-gap` explaining the missing evidence.
Keep mapping reasons, prompts, solution steps and sampling prose private.
A check counts once per distinct target across steps and supplies no individual attainment judgment.
Use the full scheduled check ID in competency mappings and coverage reviews.
Keep the Week 11 defense schedule in `labs/lab-10/lab/defense.ncl` and import it in [PLAN-11](../plans/plan/PLAN-11/plan.ncl).

The [operation-based check fixture](fixtures/operation-checks.ncl) shows both an exercise checkpoint and a quiz.
Use `expected` for the overall acceptance criteria and `operations-order` for one valid solution.
Attach knowledge actions and competency levels to the step that reveals them.
Write prerequisites in `requires`.
Keep `ta-instructions`, `hint` and `limitations` private.
Quiz questions may specify `software-need` or explain in `no-software` why the printed material suffices.

Run `uv run python -B design/helpers/plans.py` to check lecture sessions, the labs pin, Nickel sources and all weekly plans.
Validation requires the pinned labs, lectures and assessment checkouts and reports the number of weekly plans validated.
Weekly report generation checks the same pin and rejects modified or untracked lab Nickel sources before writing reports.
To add a draft, create `design/plans/plan/PLAN-NN/plan.ncl` using the next two-digit week number, starting at `01` without gaps.
To change the teaching order, move content within or between weekly plans and review prerequisites and time budgets.
Keep directory names, plan keys and evidence IDs stable.

```nickel
{
  requires = [],
  outcomes.expected.scope = "Predict which choice counts after a voter switches.",
}
```

Each file evaluates to a record.
The [plan contract](../plans/plan.ncl) checks its structure before Python resolves exercises and validates the schedule.
To check one source, run `nickel export --apply-contract design/plans/plan.ncl design/plans/plan/PLAN-01/plan.ncl` from the repository root.

Use [exercise links](#schedule-an-exercise) for lab exercises.
Check assumed operations against earlier practice in the [tool review](../views/tools.md).

Identify each plan by week and directory ID.
Put depth limits in `outcomes.expected.scope` and group knowledge by action.
Put a lecture’s optional `question` in its [session](../../lectures/lecture-01/session.ncl) and describe the [problem](#define-a-problem) where students investigate it.
A lecture may have its own title.

Import the private lab schedule directly as `lab`.
Weekly pages link to its generated `TA.md`, including draft previews.
Keep the [shared routine](../../labs/README.md) in the private checkout and write [interventions and evidence limits](../labs/README.md#link-instructions-to-operations) in the exercise.
Describe supplied materials in the student instructions and record teaching prompts in `guidance.instructor`.
Keep [release rehearsals](../labs/lifecycle.md#release-rehearsals) and [assessment rules](../assessment/assessment.md) in the course.
The supervised lab and defense link to the exam rules with `exam-reference` relative to `design/`.

The default status is `draft`.
The directory ID doubles as the plan key until you set `key` in the plan.
List earlier plan keys in `requires`.
Use [the setup plan](../plans/plan/PLAN-01/plan.ncl) as a complete example.
Lecture summaries and the defense session accept a `focus`, a budget in `minutes` and a `tasks` list of pairs such as `[[15, "Predict the result"], [75, "Compare implementations"]]`.
Timed tasks must fill the budget.
Labs 02–09 reserve 80 minutes for the shared routine.
Each scheduled lab or defense needs a matching competency target.
The [earlier teaching notes](../curriculum/scenarios.md) preserve the original examples and numbering.

Run `uv run python -B design/helpers/render/render_scope.py` from the repository root.
The uv environment supplies Python 3.13 and py-nickel.
The scope renderer generates the register, weekly overviews, activities, evidence, [schedule](../views/schedule.md), [progression](../views/progression.md) and [knowledge decisions](../curriculum/knowledge.md).
Run `uv run pytest design/helpers/tests/plans` and the [full design checks](../AGENTS.md#validate-from-the-repository-root) after editing shared inputs.

### Weekly intent

Use the [weekly questions and individual evidence](../curriculum/scenarios.md) and [exam brief](../assessment/exam.md) to decide what the week promises.
In `plan.ncl`, declare what staff accept without verification in `inputs.assumed` and what students should be able to do by the end in `outcomes.expected`.
Keep these choices independent of the schedule and the course exit targets.
Removing an exercise should leave its intended outcome visible.
Checks come from assessment operations.
Never add `inputs.checked`.

Group direct concept and principle references under `knowledge.recognize`, `knowledge.recall`, `knowledge.explain` or `knowledge.apply`.
An item can appear under several actions and in both groups, but only once per action in each group.
List direct tool references in `tools` and exact indicator levels in `levels` when the intended performance and help are clear.
The export helper selects their IDs.
Omit undecided categories.
Use `knowledge = {}`, `levels = []` or `tools = []` for a deliberate choice of none.
Use `scope` to record the task, conditions and limits, including any choice of tools or supplied help.

> **Example — Staging.**
> Students may have run a supplied command without knowing how to deploy manually.
> Keep that limit even if a later exercise asks for independent deployment.
>
> ```nickel
> let r = import "../../../registry.ncl" in
> {
>   inputs.assumed = {
>     tools = [r.tools.terminal-and-shell],
>     scope = "Run a supplied staging command with the guide available.",
>   },
>   outcomes.expected = {
>     knowledge.apply = [r.principles.replacement-reuses-mounted-data],
>     levels = [r.competencies.inspect-stored-state.indicators.compare-rows.levels.basic],
>   },
> }
> ```

Use `inputs.assumed.background` for [scoped claims](../assumptions/coverage.ncl) that do not establish an exact action or level.
Keep each claim’s `item`, `scope` and `source` together.
For uncatalogued experience, use `item = { unresolved = "Prior C and Java programming experience" }` as in [Week 1](../plans/plan/PLAN-01/plan.ncl).
An assumption supplies no evidence of a check or individual attainment.

Regenerate with `uv run python -B design/helpers/render/render_scope.py` and review [weekly intent and evidence](../plans/plan/PLAN-03/evidence.md#weekly-intent-and-evidence).
Start with the expected outcomes and follow each source to the lecture, exercise or scheduled quiz.
“Additional” means the schedule includes an action or level outside a decided category.
“Undecided” keeps omitted categories open.
An incidental tool use earns no practice credit, and a check without a matching target still appears.

For each requirement, inspect the earliest uses under the recorded guidance, including [intrinsic prerequisites](../curriculum/prerequisites.ncl).
Earlier weeks and earlier work within the week appear separately.
An opening quiz can show what was checked before the lab.
It cannot prepare students for that lab or for itself.
Only practice with matching guidance can support an independent check.
Review the scope of assumptions and support before drawing conclusions.
Planned and authored evidence stay separate.
“Unsupported” describes a gap in the mappings.
Unknown order, action, level or guidance needs further review.
Check [source limits](../views/preparation.md) before inferring an absence of teaching.

### Detailed lab plans

See the [counting plan](../plans/plan/PLAN-07/plan.ncl) for the lab schedule and assessment coverage.
Set entry, minimum and target proficiency once in the [competency records](#edit-a-competency).
Record indicator levels where an action requires, introduces or practises them.
For each question, identify what the prompt can reveal given its evidence and permitted help.
The generated weekly learning outcomes show the knowledge students practise and group indicator practice by exact level.
Keep local criteria in each checkpoint question’s `expected` field.
The [progression review](../views/progression.md) compares practice with the course target and independent checks with the proposed minimum.
It also compares each action in [knowledge.ncl](../curriculum/knowledge.ncl) with scheduled practice and checks across all weeks.
When adding a week, include its plan in the import list in `knowledge.ncl` in week order.
The [Nickel collector](../curriculum/knowledge-index.ncl) derives occurrences from those plans.
The knowledge tests compare them with the preparation analysis across all plan directories.
The [knowledge page](../curriculum/knowledge.md) distinguishes omitted decisions from explicit pending decisions.
The review groups each item’s introductions, requirements, practice and checks in week order.
Compare the weekly totals with the [direct occurrence table](../views/progression.md#direct-occurrences-by-week).
Both pending and omitted decisions remain unresolved.
After editing the decisions, regenerate the knowledge and progression pages with `uv run python -B design/helpers/render/render_scope.py` and repeat with `--check`.
An excluded item can still have additional practice or checks.
Follow the source links to review guidance, supplied information and changes of case.
The preparation section looks for earlier direct matches in schedule order.
Use the [preparation report](../views/preparation.md) for indirect prerequisites, review boundaries and entry assumptions.
Review each gap before changing a plan.
A missing mapping may reflect an incomplete draft.

The lecture session and its materials own demonstrations, prompts and timing.
The schedule owns the session budget, any routine opt-out and exercise imports.
Each exercise owns its budget, instructions, activities and checkpoint questions.
Select an activity by key with `source.activities.inspect` and read its ordered operations for guidance and expected results.
Keep weekly context and sequencing in the plan.
Record evidence limits on the check and review what the student needs to demonstrate each solution step.

> **Example.**
> In [Week 7](../plans/plan/PLAN-07/evidence.md#assessment-coverage), the baseline demonstration checks the starting state and request ID.
> The filter demonstration checks saved rows without testing either query client.

Keep instructor criteria out of `student` sections.
Students only need the generated pages.

Use unique local keys within each activity or question collection.
Enter minutes once per activity and record the intended actions in `outcomes.expected.knowledge`.
Write one ordered [operation list](#activity-operations) in each activity.
Name the exact levels that each action requires or practises.

> **Example — Lecture Polls.**
> Adapting the lookup practises `r.competencies.inspect-stored-state.indicators.query-psql.levels.intermediate`.
> A guided comparison of saved rows samples `compare-rows.levels.basic`.
> Add `match-events.levels.basic` only if the prompt also asks students to match the request and event.

The pilot review reads the linked catalogue titles, so regenerate it after renaming a record.
Commit generated documents alongside their inputs.
Use `uv run python design/helpers/render/render_scope.py --check` to detect stale output.

### Scheduling activities

List timed lecture work in `lecture.activities`.
Define lab activities in each exercise’s `exercise.ncl`.
The loader expands the lab’s `exercises` record in ascending key order and uses qualified activity and question IDs in reports.
Omit both `activities` and `activities-order` when a lecture has no individually scheduled activities.
A nonempty list must fill the lecture budget.
Lab activities must fill their own exercise budget.
Each exercise ends with one [checkpoint](../assessment/assessment.md#exercise-checkpoints).
A TA may ask any question published there.
Nest `checks-order` and `checks` inside the exercise’s single `checkpoint` record.
Supply a student-facing `prompt` for each question.
Only the prompt appears on student pages alongside the student instructions.
Keep multiline prompts in display order.
Put administration notes in `ta-instructions`, help available on request in `hint` and limits on what a response demonstrates in `limitations`.
All three fields are optional and private.

Choose a format in `kind` from `'Demonstration`, `'OralExplanation`, `'WrittenResponse`, `'ArtifactInspection` and `'Quiz`.
State the acceptance criteria in `expected`.
Set `guidance` to `guided` when instructions supply the key decisions, `independent` when students make them or `unknown` when undecided.
Give one valid method in `operations-order` and `operations`.
Describe each `action` and its observable `result`.
Accept other tools, methods and orders that meet the criteria.
Group the actions each step can reveal in `assesses.knowledge`.
Keep any prerequisites in `requires`, including when the same item needs a different action.
The review derives objectives from these steps.
Bind an assessed interface to an exact level in the solution operation’s `assesses`.
Quiz questions can declare `software-need` or explain why none is needed in `no-software`.

> **Example — Lecture Polls.**
> The student must judge whether the run reports the requested revision and is ready for the vote trace.
> The TA looks for two draft polls and matches the browser request ID to a server event with the recorded revision.
> The server reads its revision label at startup, so the match cannot establish that the working tree is clean.

Put procedural instructions in activities.
Omit IDs, activity pointers and eligibility flags.
The schedule derives `CHECK@LAB-NN//EX-NN//<key>` from the owner and local field name.
Resolve an individual solution step with `OP@LAB-NN//EX-NN//CHECK:<key>//<step>` in the lab index.
All questions follow the final activity operation, regardless of their display order.
Drafts may omit the checkpoint and show an incomplete status until they have at least one question.
An empty checkpoint is invalid even on a draft.
Quiz questions use the opening quiz time and have no exercise checkpoint.

Give each activity positive integer `minutes`, a `task` and an ordered list of `operations`.
Define each step as a field of `activities` using a local kebab-case name.
Put `activities-order` immediately above that record and list every field name exactly once in teaching order.
The Python export helper turns `activities`, `operations` and `checks` into arrays in the specified order.
Nickel callers can use `contracts.ordered source.activities-order source.activities` when they need an array.
The schedule derives `ACT@LAB-NN//EX-NN//<key>`.
Lecture activities keep the slug in `id`.
Set `actor` to `"staff"` or `"student"` in lectures.
Existing lab entries default to students.
Optional `requires` lists earlier activity keys within the same lecture or exercise.
Follow the [splitting guidance](#schedule-an-exercise) when the decision or support changes.

For labs, put the optional `problem` on the exercise.
Describe supplied materials in the instructions and decisions in the relevant actions.
Record each operation’s `result` and learning relationships.
Use `guidance` and `troubleshooting` for audience-specific help in labs.

Lecture activities require `support`.
In lectures, use arrays of short descriptions for `supplied` choices, `decisions` left to students and expected `results`.
Omit an array for unknown detail.
An empty array means the author reviewed the field and found none.
Keep staff demonstrations to exposure and assumptions.
Schedule student decisions in a separate student activity.
For paper predictions, give the expected response and identify the reasoning being tested.
Keep the anticipated path in the instructor material.
The student prompt determines which steps to supply.

### Activity operations

An [activity](../glossary.md#activity) defines one expected sequence of actions in its own context.
Each operation states what the actor does and the result an instructor could look for.
An instructor can use this path to check feasibility and preparation.
Students may choose a different path or stop early.
Only a check or observation can establish what actually happened.

See the [operation field reference](../operations.md) for the three contracts and worked examples.

The parent selects the contract.
Omit `kind` on operations.
Every operation must declare `requires`.
Write `requires = {}` when no prior learning is needed.
Activity `requires` names earlier activities in the same exercise or lecture.

- A staff activity contains `Demonstration` records.
  Set `role = "introduce"` and supply nonempty `introduces`.
  Optional `observations` describe what students should notice.
  Record student responses in a separate activity or check.
- A student activity contains `LearningOperation` records.
  Declare `practises`, nonempty `introduces` or both.
  Write `practises = {}` for supporting work with no learning target.
  Its prerequisites and the tools they require still count.
- A check contains `AssessmentOperation` records, including when a student demonstrates a procedure.
  Give a nonempty `assesses` record unless a private quiz step records a `review-gap`.
  The check supplies guidance.

For introductions, list concepts and principles together in `introduces.knowledge`.
For other relationships, put direct registry references under each [knowledge action](../model.md#what-students-should-retain) students need, attempt or demonstrate.
Use `knowledge.recognize`, `knowledge.recall`, `knowledge.explain` and `knowledge.apply` inside the appropriate relationship.
List each item and action pair once per operation.
Use `levels` alongside `knowledge` for exact indicator levels and omit unused groups.
Keep each exact level unique across relationships.
Requiring Basic and practising Intermediate on one indicator is valid.
Only exact levels count towards level coverage.

The [worked example](../operations.md#worked-example--recalling-and-applying-a-rule) shows one operation that requires recall and practises application of the same rule.
Keep each knowledge action inside its [learning relationship](../operations.md#references-and-coverage).
Weekly intent and operations both use `levels` for exact competency levels.
Use `contracts.demonstration`, `contracts.learning-operation` or `contracts.assessment-operation` to check a new record strictly in isolation.

Define a nonempty `operations` record in the [activity source](#scheduling-activities).
List every field name exactly once in `operations-order` immediately above that record.
The helper exports the `operations` array in that order.
The activity supplies the actor, task and time budget.
Keep an action separate when its result, required knowledge, tools or guidance matter for review.
Include predictions and explanations that can be shown on paper.

| Field              | What to record                                                                                                                             |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `action`, `result` | A specific action and its expected observable result                                                                                       |
| `role`             | `assume` for a familiar action, `introduce` for a demonstration, `guided` or `independent` for practice, `practise` if guidance is unknown |
| `requires`         | Prior concepts, principles or exact levels needed for this action                                                                          |
| `introduces`       | Material modelled by staff or discovered by students                                                                                       |
| `practises`        | Performances students attempt with the stated guidance                                                                                     |

In [lecture and lab operations](../operations.md#worked-example--week-1), omit operation `tools` and reference competencies only by exact level.
Record setup and conditional availability in the exercise instructions.
Keep concept and principle references even when the operation has no competency target.

Each exact level contributes all its [declared tools](#edit-a-competency) under the relationship that references it.
A tool-free level contributes evidence of the performance without claiming an interface.
Guidance and the student’s actual result still limit what a planned opportunity demonstrates.

> **Example — Comparing rows.**
> Week 7 separates `query-pgadmin` and `query-psql` from `compare-rows`.
> The comparison itself requires only the keys and values.
> Keep separate evidence for executing the query in each client.

In lectures, an operation inherits activity support unless it specifies its own.
Keep evidence of assistance and any limits on a check with the check.

> **Example — Reading the weekly tool reports.**
> In Week 1, a failed executable lookup provides only shell evidence.
> In Week 3, compare recorded start times and paths separately from direct Compose commands and live Docker mount readings.
> A retry and keyed readback alone leave curl proficiency open.
> In week 4, students connect to the assigned host, open and recheck the forwarded viewer over SSH, and match fresh events in a prepared OpenObserve view.
> In week 7, students adapt a psql lookup and repeat it against saved rows independently, then interpret the supplied join and compare grouped counts with guidance.
> Running a supplied replay script provides no evidence of practising the Python interpreter.

Prerequisites earn no practice or assessment credit.
Instructor explanations and student discoveries count as exposure.
Keep broad lecture activity links in `teaching` when the source leaves the action or proficiency level unresolved.

Use `changed-case` on activity operations when the comparison is known.
In checks, describe the actual scenario in the prompt and solution.

> **Example — Storage.**
> In the [mount demonstration](../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl), students predict which votes a different empty volume would expose.
> The prediction applies the principle of volume reuse.
> Explaining the observed lookup tests a separate action on the same principle.

> **Example — Lecture Polls.**
> In the [worked activity](fixtures/operation-levels.ncl), students compare supplied query results for poll 17.
> This practises `compare-rows/basic` with guidance.
> To check poll 18 independently, they must already know how to choose the comparison keys.
> The second comparison requires `compare-rows/intermediate`, so the earlier practice leaves a gap to investigate.

Use the [registry](../registry.ncl) for these learning references.
Select an operation directly with `source.activities.inspect.operations.adapt-lookup`.
Write nested record literals so the Nickel language server can follow the keys and show field documentation.
With lab 02 exercise 04 imported as `ex`, Ctrl+click the last `staging` in `ex.activities.staging.operations.staging` to open that operation.
Hover over `action` in its definition to read the field documentation.
The exercise contract supplies local IDs and the lab schedule qualifies them automatically.
For a lecture with scheduled activities, set `plan = "PLAN-NN"` and apply `| contracts.lecture` to the whole session.
The contract derives `OP@PLAN-NN//ACT:<activity>//<key>` from the session scope, activity ID and operation key.
Reviews and generated views reference operations by that full `OP@…` identity.

> **Example — Lecture Polls.**
> Students receive a lookup for a different voter.
> They must choose both filters themselves.
> The `adapt-lookup` operation in [ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/brief.md#exlab-07ex-02) uses a composite key and practises inspecting stored state.
>
> ```nickel
> {
>   operations-order = ["select-key", "adapt-lookup"],
>   operations = {
>     select-key = {
>       action = "Identify the two filters for Ana’s vote in poll 17.",
>       result = "The lookup needs both poll and voter.",
>       role = "assume",
>       requires.knowledge.apply = [r.concepts.composite-key],
>       practises = {},
>     },
>     adapt-lookup = {
>       action = "Adapt the lookup in psql to isolate Ana’s vote before the switch.",
>       result = "The selected row shows A in poll 17.",
>       role = "independent",
>       requires = {},
>       practises = { levels = [r.competencies.inspect-stored-state.indicators.query-psql.levels.intermediate] },
>     },
>   },
> }
> ```
>
> Supplying both filters would remove the need to choose the key.
> Seeing the same row would then tell us less about independent selection.

### Schedule an exercise

Edit [student instructions](../labs/README.md#lab-owned-nickel-specifications) in the private lab.
Import the spec under its local `EX-NN` key in the `exercises` record of `lab/lab.ncl`.
Leave `key` and `id` out of the exercise source.
The [schedule function](../labs/schedule.ncl) supplies both fields when the loader evaluates the lab.
Give the exercise its own problem, starting state, time budget and observable result.
Share setup instructions and provide a fresh fixture when another exercise could have changed the state.
An exercise can require prior learning.
It must work without completing another exercise.
Keep optional instructor notes in `instructor.notes` and acceptance criteria in each checkpoint question’s `expected`.
Drafts can include private sections in `instructor`.
Split activities when the decision, support, working state or expected evidence changes.
Describe the software behavior students need in the task and its expected results.
Use the local slug as the field name in `activities`.
Use lowercase kebab-case for activity keys.
Start each key with a letter and separate words with a single hyphen.
List activity dependencies in teaching order.
Standalone lab validation checks the referenced items and levels against the registry.

#### Worked example — Compare two repairs

This excerpt from a possible `exercise.ncl` shows the checkpoint and activities for a repair comparison.

```nickel
let r = import "../../../../../design/registry.ncl" in
{
  checkpoint = {
    checks-order = ["compare-counts"],
    checks = {
      compare-counts = {
        prompt = "Which input separates the candidates, and how do the counts show it?",
        kind = 'Demonstration,
        guidance = "independent",
        hint = "Try predicting the counts before running either candidate.",
        expected = "Identify a distinguishing input and justify the verdict with both counts.",
        limitations = "One example cannot establish correctness on other inputs.",
        operations-order = ["predict", "compare"],
        operations = {
          predict = {
            action = "Choose a matching pair and predict both tallies.",
            result = "The predicted counts differ.",
            requires = {},
            assesses = { levels = [r.competencies.evaluate-repairs.indicators.predict-patches.levels.basic] },
          },
          compare = {
            action = "Run both candidates on the pair and compare the counts.",
            result = "Only one output agrees with the rule.",
            requires = {},
            assesses = { levels = [r.competencies.evaluate-repairs.indicators.compare-runs.levels.basic] },
          },
        },
      },
    },
  },
  activities-order = ["compare"],
  activities = {
    compare = {
      minutes = 15,
      task = "Choose a pair that distinguishes the candidates and compare their results.",
      operations-order = ["predict-tallies", "run-candidates"],
      operations = {
        predict-tallies = {
          action = "Use the supplied test oracle to predict both tallies for a matching pair.",
          result = "The predicted counts differ.",
          role = "independent",
          requires.knowledge.apply = [r.concepts.test-oracle],
          practises = { levels = [r.competencies.evaluate-repairs.indicators.predict-patches.levels.basic] },
        },
        run-candidates = {
          action = "Run the supplied candidates on that pair.",
          result = "Only one output agrees with the rule.",
          role = "guided",
          requires = {},
          practises = { levels = [r.competencies.evaluate-repairs.indicators.compare-runs.levels.basic] },
        },
      },
    },
  },
}
```

In `lab/lab.ncl`, import the exercise under `EX-04` in the `exercises` record.
Scheduling it in Lab 07 gives the question the ID `CHECK@LAB-07//EX-04//compare-counts`.

#### Check a schedule

Give each exercise the sum of its activity minutes.
The exercise budgets plus the [shared routine](../labs/README.md#compare-planned-and-observed-minutes) must fill the independent session budget.
Omit `routine` to include it or set `routine = false` to opt out.
Put lecture requirements in `software-need` on the activity and quiz requirements on the question.
Use `no-software` with a reason for work that needs none.
Describe deployment in application configuration and shared setup.
Record starting conditions and reset steps in the relevant exercise.
Keep private preparation in instructor notes and track unfinished work in Backlog.

Run the renderers below.
The implementation brief is `brief.md` beside `plan.ncl`.
Check the terminal for directory results.
The loader reads the gitlink from the course index and checks that commit’s tree in the private labs checkout.
Stage a changed pin before checking it.
A missing commit in the labs checkout fails validation.
Missing imported lab sources prevent regeneration.
Students can read the generated pages without those sources.
A verified directory establishes only that the path exists.

### Granular teaching links

See the [persistence plan](../plans/plan/PLAN-03/plan.ncl) and its [generated table](../plans/plan/PLAN-03/evidence.md#teaching-links).
Select concept, principle and competency records from the [registry](../registry.ncl).
Membership and reading links never supply teaching roles.

- List lecture exposure in `lecture.introduce` and tools in `mentioned-tools` or `demonstrated-tools`.
  Use `contracts.lecture-links` for a summary session and `contracts.lecture` for a session with activities.
- For learning across a lecture activity or slide, list each target once in `teaching`.
  Give each item one role from `assume`, `introduce`, `guided`, `independent` or `practise`.
  The export helper converts the list to a map from item IDs to roles.
  Record narrower links on the [operation](#activity-operations) where they apply.
  Activity `requires` orders earlier activities.
  Operation `requires` names prior learning.
- Record the concepts, principles and indicator levels each check samples on its solution operations.
  Choose `guided`, `independent` or `unknown` for the check’s `guidance`.
  Classify checks in [competencies.ncl](../curriculum/competencies.ncl) under `checks.<plan key>`.
  Use `pilot` for the counting week and the **Week 7 pilot** shortcut to review its published checks.

> **Example.**
> In [Lecture 08](../../lectures/lecture-08/session.ncl), `introduce` includes `r.concepts.test-oracle`.
> The session lists `mentioned-tools = [r.tools.github-actions]` and `demonstrated-tools = [r.tools.pytest]`.
> The first slide declares `teaching = [{ item = r.concepts.test-oracle, role = "introduce" }]`.

## Weekly planning review

Open [weekly readiness](../views/readiness.md) before scheduling a new pilot.
Run `uv run python -B design/helpers/render/render_readiness.py` after changing the sources.
Use `--check` to detect drift.
Keep editorial status, build availability and observed support separate.

| Level                        | Evidence to inspect                                                                                                      |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Outline                      | Expected scope and time budgets                                                                                          |
| Learning design              | Practice mapped to indicator levels. Checks have evidence, limits, a classification and a reviewed proficiency mapping.  |
| Activity design              | Scheduled work, lecture activity details and tools for operations and sampled checks                                     |
| Implementation specification | Scheduled exercise implementations and direct software needs for lectures, draft exercises and checks                    |
| Rehearsal                    | Instructor acceptance and a timed walkthrough on the matching build and environment with observations for every activity |

Inspect fixtures, reset steps and observable results in each [lab exercise directory](../labs/README.md#exercise-layout).
The first four levels report fields independently.
Broken references fail validation.
An omitted list is unknown.
Use an empty list only for a reviewed absence.
The defense has no lecture, so lecture requirements are inapplicable there.
Use `no-software` to explain why an activity needs no software.

### Review the two pilots together

| Question                                      | [Week 3](../views/readiness.md#week-3)                                                                                       | [Week 7](../views/readiness.md#week-7)                                              |
| --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| What did the student decide?                  | Predict which vote survives a storage change before revealing the result. A supplied lookup leaves probe selection untested. | Select poll and voter filters before hints. Record which decisions a hint supplied. |
| What would discriminate between explanations? | Compare absence with failed access and reattach the original volume.                                                         | Check voter identity and the control poll even when the total agrees.               |
| What still needs evidence?                    | The pilot lacks an executable lookup. Verify laptop and staging separately.                                                  | Time the local trace, reset and both replays at the pin.                            |

For other weeks, identify a changed case and record which decisions remain independent.
Schedule each exercise once and identify the software required for each decision.
Keep the two pilots' interface choices local to them.

### Record a judgment or rehearsal

Store optional evidence in `plans/plan/PLAN-NN/review.ncl` beside the plan.
Copy the current input revision printed in the generated weekly review only after inspecting those inputs.
It covers the plan, lecture material, session, slide coverage, referenced indicator definitions, professional task, check classifications and scheduled catalog records.
It also includes the private lab’s top-level Nickel files and exercise specs, including draft prompts.
A changed input makes prior evidence stale.
Repeat the affected review or walkthrough before updating the revision.

- In the `review` record, record `revision`, `reviewer`, the judgment of decision quality in `decisions`, and the judgment of evidence sufficiency in `evidence`.
  Use `verdict = "accepted"` or `"revise"`.
- Before rehearsal, set top-level `expected-environment` in `review.ncl` to the required configuration, including platform and deployment details.
  Use the lab commit pinned in the course.
  Report each activity’s observed `result` in a record such as `rehearsal.observations."ACT@LAB-07//EX-04//compare" = { result = "Matched the expected count" }`.
  Include draft activities by their report ID.
- In the `rehearsal` record, record `revision`, `observer`, the tested `build` and observed `environment`, measured `minutes` and unresolved `deviations`.
  Keep the actual configuration even when it differs from the target.
  A mismatch makes the run stale and missing configuration leaves it incomplete.
  The budget covers the scheduled investigation or defense work excluding the shared routine.
  Use `deviations = []` only after checking for discrepancies.
  Record a successful run as `verdict = "passed"`.
  A passing run must cover every activity within budget and leave no unresolved deviations.
  Retain sensitive traces in the private repository.

## Export the public curriculum dataset

Use `--student` for the separate [student contract](explorer/student.py) and [student interfaces](explorer/studentDataset.ts).
Weekly goals, term introductions, tool reuse and skill practice come from the same evidence and helpers as the handbook.
Treat empty resources and missing opportunities as incomplete information.
Topic membership is a navigation aid.
Review new fields for publication before exposing them, including unused browser data.

```sh
uv run python -B design/helpers/export_explorer.py --student --output /tmp/student.json
uv run python -B design/helpers/export_explorer.py --student --check --output /tmp/student.json
```

Run the [exporter](export_explorer.py) from the repository root with the same checkouts as the preparation review.
Each build validates the serialized JSON against [contract version 3](explorer/contract.py) and generates [TypeScript interfaces](explorer/dataset.ts) from the same fields.
Commit the interfaces alongside contract changes.
The snapshot is an intermediate build product.
Use `--output` to inspect a copy or compare it with a fresh build.

```sh
uv run python -B design/helpers/export_explorer.py --output /tmp/course.json
uv run python -B design/helpers/export_explorer.py --check --output /tmp/course.json
```

Without `--output`, the build validates the snapshot in memory.
Use `--check` to check the interfaces without writing files.
Increment the literal `version` for incompatible changes and update consumers together.

- `entities` owns each catalogue, schedule and unresolved ID once.
  Follow `relations` from origin to target for topic membership, containment, indicator levels, tools, competency mappings and prerequisites.
  Each `source` is a Markdown path relative to the course checkout.
  Readers need that checkout to open it.
- `catalogue` adds public target descriptions, weekly problems, evidence gaps and timed activities.
  `progression` preserves the competency review by week with links to classified checks.
- `weeks` records review scope and `mappings` contains only positive weekly teaching roles.
  A missing role is a gap only when the week's `reviewed` list includes the item.
  Otherwise its coverage is unknown.
  `decisions` compares knowledge actions or indicator expectations with the scheduled evidence.
  `checks` preserves classifications and incomplete mappings even when no target is known.
- `events` follows preparation display order.
  Each event identifies its week and owner, operation number (zero when absent), exact item, actions, tool level when applicable, guidance and evidence stream.
  IDs hash the public location, operation ordinal, item, role, level, stream and repetition number.
  Repeated operations keep separate IDs.
  Empty support means no public detail is supplied.
- `findings` groups trigger event IDs for each demand path, including repeated targets in a check.
  Read the path from the demand to the required item.
  Each step cites the requirement and its source.
  Use the earlier, later and uncertain event IDs for precedence.
  Only `matches` satisfy the preparation rule.
  Check comparisons and sampling classifications use the assessment view’s rules.
  Display order alone cannot establish it.
  Unresolved endpoints have their own entities and cycles remain explicit.
- `boundaries` preserves the separate exercise entry and step review.
  `background` records weekly assumptions with their sources.
  A `sequence` relation means the origin explicitly follows the target.
  Treat downstream uses as candidates for review when moving an activity.

Project only approved public fields from [shared course evidence](course_evidence.py).
Keep private quiz operations, answer keys, sampling notes, staff instructions, student records and filesystem paths out of the payload.
A quiz contributes its public check ID, classification and target metadata with a generic title.
Teaching support comes only from lectures and labs.
The [export tests](tests/test_explorer_export.py) check private-field isolation, reference integrity and agreement with the analyses.

## Build the offline explorer

The [instructor index](../views/README.md) is authored Markdown.
Update the selected findings with the evidence and run `uv run pytest design/helpers/tests/test_instructor_index.py`.
Use the [output table and complete check sequence](../AGENTS.md#edit-the-sources) for generated pages in `design/views/`.
Edit the [Week 1 setup](../plans/plan/PLAN-01/setup.md), [rehearsal notes](../delivery/rehearsal.md), [scenarios](../curriculum/scenarios.md) and [Week 7 pilot](../curriculum/week-7.md) directly.
Run the [publication tests](tests/test_public_views.py) after changing shared inputs or the export contract.

Enter `nix develop` at the course root for Node, npm and Python.
Install the locked packages and Chromium once with network access.
The public fixture and browser test need no private checkouts.

```sh
cd design/helpers/explorer
npm ci
npx playwright install chromium --only-shell
npm run check
npm test
npm run build -- fixture.json --output /tmp/fixture.html
cd ../../..
```

For publication, [export the current public snapshot](#export-the-public-curriculum-dataset) to `/tmp/course.json`.
From the repository root, build and commit [the single HTML file](../views/explorer.html).
For drift checks, export a fresh snapshot and run only the second command to compare without overwriting the page.

```sh
npm --prefix design/helpers/explorer run build -- /tmp/course.json
npm --prefix design/helpers/explorer run build -- /tmp/course.json --check
```

Build the [student explorer](../../students/views/explorer.html) with the separate student export from the same section.
Use `uv` for its validator and keep the matching wiki checkout available when building.
The [student browser test](explorer/student.test.mjs) copies the published file to a temporary directory and verifies keyboard searches, linked activities, recovery and the embedded payload.

```sh
npm --prefix design/helpers/explorer run build -- /tmp/student.json --student
npm --prefix design/helpers/explorer run build -- /tmp/student.json --student --check
```

The build validates the input with the Python contract before embedding it.
Anyone with the file can inspect the full JSON.
Use only reviewed public exports.
Open the downloaded file directly with JavaScript enabled.
The page needs no server or network connection.

## Compare course evidence

Use [`CourseEvidence.load()`](course_evidence.py) with the [pinned checkouts](../AGENTS.md#validate-from-the-repository-root) to read the eleven plans and their imported schedules.
Build a new snapshot after editing a source.
Use `snapshot.teaching` and `snapshot.coverage(plan, item, column)` for broad teaching links and reviewed gaps.
Use `snapshot.scheduled` for exact scheduled actions and levels, `snapshot.weekly` for weekly teaching and `snapshot.preparation` for the full prerequisite analysis.
The weekly analysis omits external project and exam evidence.

Open `with snapshot.database() as db` to query the [competency model](competency_model.py), catalogue, expectations, schedules and evidence in memory.
Count minutes from `activity` and checks from `prompt` before joining to targets or topics.
Use `export_events(db)` for individual occurrences and the analysis objects for findings and prerequisite paths.
The database and these internal rows contain private material.
Select approved fields explicitly before publishing anything.

To compare a migration with the report inputs at course revision `56e267b`, use the same pinned sources and run these commands from the repository root.

```sh
uv run python -B design/helpers/compare_evidence.py > /tmp/course-evidence.json
diff -u design/helpers/fixtures/evidence-56e267b.json /tmp/course-evidence.json
```

Each pair gives a row count and a SHA-256 digest of the sorted rows, including duplicates.
The comparison covers evidence identities, preparation findings, topic membership, teaching links, competency mappings, coverage, progression and the unformatted schedule and progression views.
The historical baseline fingerprints the retired topic and progression reports.
Expect a different report digest after the migration.
The Week 5 citation now points to [the preserved access scenario](../curriculum/scenarios.md).
That change affects the preparation and findings digests as [verified after retirement](../curriculum/reviews/instructor-views.md#after-retirement).
Investigate differences against the original sources before accepting a new baseline.

## Review preparation before use

Open the [weekly preparation review](../views/preparation.md) to inspect each demand and its earlier opportunities.
Use the numbered links to compare decisions, performance and support.
The [renderer](render/render_preparation.py) runs the [exercise trace](#trace-exercise-prerequisites) and the demand analysis on the same plans.
An exercise can have earlier teaching while preparation for a particular decision remains unknown.
Take unresolved assessment paths to [the existing review](../curriculum/reviews/README.md).

Use the [assessment review](../views/assessment.md) to compare the exact targets of one check with earlier practice, eligibility and the limits of individual evidence.
The [renderer](render/render_assessment.py) groups operations by check and target using the same demand paths as the preparation review.
Keep checkpoint classifications in [competencies.ncl](../curriculum/competencies.ncl) and update the policy summary when the [assessment rules](../assessment/assessment.md) or [individual exam](../assessment/exam.md) change.
Only publish quiz identifiers, eligibility metadata, guidance, mapped targets and review status.
Keep prompts, solutions, sampling details and instructor notes private.

Use the [item catalogue](../views/explorer.html) to trace introductions and practice before each direct or indirect demand.
The [renderer](render/render_preparation.py) uses the [course analysis](course_coverage.py), [weekly plans](../plans/README.md) and [evidence sources](../curriculum/reviews/README.md) governed by the [coverage contracts](../curriculum/coverage-types.ncl).
Maintain [wiki terms](../../wiki/README.md) and [competencies](../competencies/README.md) through the [shared registry](#shared-nickel-registry).
Follow the [teaching model](../model.md) when recording support and evidence.

The preparation views and revision guide use `weekly_events(plan)` to combine scheduled activities and checks with the evidence listed below.
For [operation-based checks](fixtures/relationship-actions.ncl), the index records the required and assessed actions and exact levels separately at the time of the check.
The preparation report counts each target once per check and retains the operations that elicited it.
A solution’s `requires` records prior learning needed at the check.
Only tools declared by levels in `assesses` contribute assessed interfaces.
In activities, `requires` creates an assumption and `introduces` records an introduction.
Only `practises` records a student attempt at a target.
The role describes guidance.
A tool used incidentally earns no practice credit.
The instructor report uses [course prerequisites](../curriculum/prerequisites.ncl) and scoped background from `inputs.assumed.background`.
Keep claims and their sources out of student revision.
Missing materials leave coverage unknown.
Use `scope_id` to identify the same decision across activities and requirements.
Keep the explanation in `scope`.
These renderers need the private assessment checkout to resolve each scheduled quiz ID.
Run `git submodule update --init --checkout -- assessment` from the repository root.

- Reserve `practice-evidence` for practice without an equivalent scheduled operation.
  Keep the week 2 communication prompt and the unresolved week 5 response match at week end.
  Use `sampling` for a quiz question.
  Only exercise checkpoints and individual quiz questions define checks.
  Plans import [exam evidence](../assessment/exam.ncl) by key.
  The coverage generator looks up [Software Project evidence](../curriculum/swp-evidence.ncl) by plan key.
- Give each action its own item, role and evidence stream.
  Record performance, guidance, support and scope where known, and give local demands a reason.
  Use `locator` for a passage within the owner or `source` for a separate citation.
  A planned action inherits known operation or check guidance when omitted.
  An authored prompt establishes only the help recorded for that prompt.
- Set `refines = true` only to add detail to one existing scheduled action with the same item and role.
  Separate actions on the same item stay separate by default.
- Listing a reading alone gives no preparation credit.

With the [instructor checkout](../labs/lifecycle.md#instructor-checkout), run these commands from the repository root.

```sh
uv run pytest design/helpers/tests/test_course_coverage.py design/helpers/tests/test_weekly_evidence.py design/helpers/tests/test_preparation.py design/helpers/tests/test_assessment_view.py design/helpers/tests/test_prerequisites.py
uv run python -B design/helpers/render/render_preparation.py --check
uv run python -B design/helpers/render/render_assessment.py --check
uv run python -B design/helpers/render/render_revision.py --check
```

Each check compares the formatted result with the saved page without writing it.
A missing or stale assessment view, preparation view or [student revision table](../../students/revision.md) fails its check.
Invalid references such as a nonexistent lab operation fail analysis.
Curriculum findings remain advisory.

After changing the evidence, regenerate all three pages, review the diff and repeat the checks.

```sh
uv run python -B design/helpers/render/render_preparation.py
uv run python -B design/helpers/render/render_assessment.py
uv run python -B design/helpers/render/render_revision.py
```

## Review topic coverage by week

Open [topic coverage](../views/explorer.html) to follow an item across scheduled weeks.
Filter concepts and principles by the [wiki articles](../../wiki/CONTRIBUTING.md#writing-a-topic-article) that define or explicitly include them.
A shared item appears under each of its topics.
Clear the topic filter to find items without a topic.
The [linked teaching time](../views/schedule.md#linked-teaching-minutes) counts each activity with explicit exposure or practice once, even when several items share it.

By default, missing roles are unknown.
After reviewing **all** lectures, activities, operations and checks for an item in a week, add its ID to a top-level list such as `reviewed-items = ["CONCEPT@TOPIC:containers/storage//named-volume"]` in the plan record.
Select **Show reviewed gaps and unknown roles** on the item to inspect missing roles.
Revisit the list when editing the plan.
Topic and worked example readings alone establish no teaching roles.

Regenerate after changing topic members, catalogue titles, teaching links or weekly plans.
Run these commands from the repository root, then [rebuild the explorer](#build-the-offline-explorer) and commit the views with their inputs.

```sh
uv run python -B design/helpers/render/render_scope.py
uv run python -B design/helpers/render/render_scope.py --check
uv run pytest design/helpers/tests/plans
uv run pytest design/helpers/tests/test_workload.py
```

### Mapping changes from design guides

The first wiki-based report kept all 84 item and week rows, including each source, role and guidance level.
Weeks 3, 4 and 7 retained 170, 100 and 190 minutes respectively.
The old Containers group maps to [container storage](../../wiki/containers/storage.md).
Published port still appears there and in [networking](../../wiki/networking.md).
The database and networking groups kept their members.
Authorization moved from Security to [access](../../wiki/access.md).
Quality’s measurement boundary and Testing’s test oracle now appear together because [one article](../../wiki/testing.md) defines both.
[Quality](../../wiki/quality.md) also includes measurement boundary.
The additional rows in weeks 3, 4 and 7 record unknown roles and add no teaching time.

### Trace coverage across plans

- In the [persistence plan](../plans/plan/PLAN-03/plan.ncl), the instructor introduces the writable layer and named volume.
  Students practise inspecting mounts and compare their prediction with what survives replacement.
  They can explain the result using [PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data](../../wiki/containers/storage.md#replacement-reuses-mounted-data).
  The Containers reading gives no evidence of practice with build caching.
- In the [staging plan](../plans/plan/PLAN-04/plan.ncl), students investigate a service reachable only from the VM.
  They inspect the [published port](../../wiki/networking.md#published-port), which belongs to both Containers and Networking, and trace the proxy route.
  The Networking reading alone would hide that overlap.
  The task gives no reason to count storage again.
- In the [vote count plan](../plans/plan/PLAN-07/plan.ncl), ACT@LAB-07//EX-02//join draws on database inspection, log correlation and source navigation.
  Students match a local event to a request and locate the write.
  All three operations count as guided practice, but the tracing activity contributes its minutes only once.
  A passing API check cannot establish that the student found the code independently.

### Trace exercise prerequisites

Open the [prerequisite review](../views/preparation.md) to compare each exercise’s inferred entry requirements with earlier teaching.
The review walks activities and operations in order, counting a requirement at entry when no earlier step in the exercise introduces or practises it.
The report also shows activity assumptions and each operation’s `requires` at the point of use.
Only earlier operations can prepare a later operation within the same activity.
An unsequenced activity link cannot establish that order.
The report shows other exercises in the same lab for context.
They cannot satisfy an exercise’s prerequisites.
Unscheduled proposals, deployed services and check prompts earn no teaching credit.
For exercise checkpoints, the last column shows targets derived from the solution operations.
Follow its link for the prompt and limits.
An unplaced check has unknown order.
Guidance left unspecified stays unknown.

Use `reviewed-items` only after reviewing that week’s mapping for the item.
A missing role is a confirmed gap only if every week through use has been reviewed for it.
A later role can still be visible when earlier coverage is unknown.
Generating the prerequisite review requires the same pinned labs checkout as weekly plan validation.

```sh
uv run python -B design/helpers/render/render_preparation.py
uv run python -B design/helpers/render/render_preparation.py --check
uv run pytest design/helpers/tests/test_prerequisites.py
```

> **Example — Lecture Polls.**
> A student matches `POST /polls/17/vote` to the FastAPI route `POST /polls/{poll_id}/vote`, then follows the handler to the write.
> FastAPI also manages application lifespan.
> Locating the write requires no decision about startup or shutdown.
> The `locate-handler` operation of `ACT@LAB-07//EX-02//inspect` assumes [source navigation](../competencies/cmp/locate-code.md).
> Guided practice in `ACT@LAB-07//EX-02//join` comes later.
> The filter demonstration samples stored state, leaving independent navigation untested.

## Review planned tool exposure

Start with [first tool exposure and reuse](../views/tools.md) to find the weeks with the most first records and interfaces with no later mapped use.
Open a week for the exact operations and the [explorer](../views/explorer.html) for each interface across weeks.
The tool review covers scheduled teaching.
The explorer also includes Software Project expectations.
Setup and staff provisioning alone supply no evidence of practice.
Keep `lecture` and each literal `id` assignment on separate lines so evidence links can point to the corresponding source lines.
Use the wiki tool references on each exact level.
Each category is independent.

- In `lecture`, use `mentioned-tools` and `demonstrated-tools` arrays of TOOL IDs.
  An omitted array means unknown.
  An empty array means reviewed with no tools in that category.
- Review each [operation](#activity-operations), including quiz questions and exercise checks.
  The operation contract rejects `tools`, whole competencies and bare indicators.
  A tool-free level remains visible in the evidence list.
  An exercise without activities leaves practice and assumptions unknown.
- Only `Sample` profiles contribute individual practical assessments.
  Keep private quiz solutions in the assessment checkout.
  The tool review exposes only their completeness.
  Read the operation evidence for distinct levels and relationships behind each weekly total.

A question mark alongside named tools means the list may be incomplete.
The report counts each newly encountered interface once per week, even when several operations use it.
Incomplete earlier coverage leaves the introduction count unknown.
Positive evidence still confirms reuse across gaps.
Prerequisite warnings distinguish unknown practice history from reviewed records without earlier practice at the same level.
Tool assumptions are checked in operation order.
Exercise questions follow the last operation of the exercise.
Without a checkpoint, only previous weeks establish prior practice.
Regenerate after changing the inputs, including operation links or tool titles, and commit the review with them.

```sh
uv run python -B design/helpers/render/render_tools.py
uv run python -B design/helpers/render/render_tools.py --check
uv run pytest design/helpers/tests/test_tools.py design/helpers/tests/test_tool_claims.py
```

## Review exit competencies

Open the generated [competency catalogue](../views/explorer.html) locally in a browser.
The file works offline with no server or database installation.
Choose **CMP targets** and open a target for its timeline across all plans.
The catalogue reads descriptions from CMP sources and prerequisites from the plans.
In `progression`, give each plan key a list of rows with the stage, applicable CMP IDs from its `practice` list and a decision review.
Use `Modelling`, `Guided practice`, `Independent attempt`, `Independent assessment`, `Assumed` or `Unknown support`.
Describe who selects the observation, predicts and explains it, the available help and what changes on the next attempt.
Keep separate rows when help changes.
Cite the prompt in the linked plan and record any actual hints during delivery.
Missing reviews retain unknown support.
Operation IDs identify the lecture or exercise where students practise each level.
The schedule determines the week of each question.
A result measures behavior only.
Review these judgments after changing a prompt or its support.

Start with **CMP targets** to compare practice, guided observations, automatic results and proposed individual evidence.
Use **Weekly problems** to review each session’s professional task and limits.
Choose **Week 7** and compare `CHECK@LAB-07//EX-03//replay-demo` with the [API grading rules](../assessment/assessment.md#week-7-counting-checks).
Return to the results to keep the same filters.
Use **Evidence gaps** to compare individual targets with the minimum performance guaranteed by [passing rules](../assessment/assessment.md#passing-criteria) and distinguish it from the proposed [exam evidence](../assessment/grading.md).

[Export and rebuild the explorer](#build-the-offline-explorer), run `uv run pytest design/helpers/tests/test_competencies.py` and commit the regenerated HTML with its inputs.
The [catalogue model](competency_model.py) builds an in-memory database.
Edit the [interface](explorer/App.svelte) and [path review](explorer/Paths.svelte) for presentation changes.

- Keep the stable plan keys in [teaching plans](../plans/README.md) and [competencies.ncl](../curriculum/competencies.ncl) aligned.
  Each plan supplies expected outcomes, scope and scheduled tasks.
  Add a professional task, reason, [2026 assignment reference](../curriculum/swp-evidence.md) or explicit assumption, and a concrete counterexample to full proficiency.
  List registry references such as `cmp.trace-behavior` in each target’s `practice` array and use `check-targets` for additional broad competency links.
  In `gaps`, use keys such as `"%{cmp.trace-behavior}"` to describe each competency’s remaining limit, including those with no scheduled practice.
  The automatic-only warning considers agreed checks alone so proposals cannot hide a gap.
  The routine profile sets the intended autonomy and permitted aids unless the plan has its own profile.
  Practice can include more help.
- Edit local actions, prerequisites, checkpoints and evidence limits in the [lab specifications](../labs/README.md#lab-owned-nickel-specifications).
  Classify each check in the competency file by agreement and evidence type.
  List the targets each solution operation can reveal in `assesses`.
  Describe what to look for in `expected`.
  Classify support in `guidance` and explain in `limitations` how supplied help affects what the check can establish.
  Missing levels remain unresolved.
  The progression review compares scheduled practice and assessment opportunities with course expectations.
  The competency review combines the owners of these levels with `check-targets` and marks any remaining broad links unresolved.
  Neither review awards credit or establishes individual attainment.
  The pilot inherits the counting plan’s prerequisites at entry.
- Put prerequisites before dependents in both schedules.
  A cycle always contains a self-reference or forward edge, so the ordering check rejects cycles as well as unknown prerequisites.
  Correct the reference or teach the prerequisite earlier, then rerun the checks.
  The existing pilot validator also checks timing, coverage and checkpoint references.
  SQLite enforces unique links and valid endpoints.
- Read activity totals from the activity records, never by summing indicator rows.
  Week 7 has four exercises totaling 100 minutes.
  Count each replay once even when it practises several skills.
  Outside the pilot, activities describe the whole session including setup or transitions.
- Review the period prompts and final criteria against the assessment documents whenever rules change.
  A sampled checkpoint can satisfy a participation requirement even with help.
  Only agreed required minima count toward guaranteed proficiency in the coverage query.
  The exam criteria are proposed rubric rows.
  None establishes an agreed minimum.
  The gap explanations are instructor judgments, not automatic deductions from scores.
  Revisit them, the template and regression expectations if a rule changes.

## TA workload

Open the [weekly workload review](../views/workload.md) for student budgets, TA scenarios and defense capacity.
Regenerate and check the [student time guide](../../students/views/workload.md) alongside the review with the commands below.
The [renderer](render/render_workload.py) counts each session once and compares the tasks inside it with the available minutes.
If the [time constraint](../constraints/con/course-workload.md), [independent allowance](../views/workload.md#student-minutes-by-week) or [defense pilot](../assessment/competency-evidence.md#what-the-exam-can-establish) changes, update the numeric assumptions in the renderer and rerun `uv run pytest design/helpers/tests/test_workload_view.py`.

Regenerate the review after changing schedules or scenario inputs, then check for drift.

```sh
uv run python -B design/helpers/render/render_workload.py
uv run python -B design/helpers/render/render_workload.py --check
```

Run `uv run python design/helpers/simulate_workload.py --all` to compare teaching plans.
See the [study guide](../studies/ta-workload/README.md) for scenario inputs and skipped plans.
