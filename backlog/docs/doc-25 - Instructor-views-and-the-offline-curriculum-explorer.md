---
id: doc-25
title: Instructor views and the offline curriculum explorer
created_date: '2026-12-30T12:48:02Z'
updated_date: '2026-12-30T21:05:40Z'
labels:
  - design
  - curriculum
  - instructor-views
---
## Start with an instructor’s decision

Before teaching Week 4, I need to know what students must already be able to do. When reviewing a checkpoint, I need to know which decision the students make for themselves. When moving an exercise, I need to see what later work relies on it. Each question deserves a short answer with a path back to the evidence.

Keep course intent in `design/curriculum/`, teaching plans in their existing weekly directories and cross-course reviews in `design/views/`. Make the Markdown useful on GitHub. Use a single offline Svelte and TypeScript explorer for detailed searches across weeks. Keep the course editable through its existing sources.

## Where to start

Paths in the tables are relative to `design/` unless a narrower directory is named. The [tracked work](#tracked-work) lists the tasks for reaching this layout.

| File | Instructor question | What belongs here |
| --- | --- | --- |
| `README.md` | Where do I start? | Direct routes to curriculum, plans, instructor views, student revision and the editing guide. |
| `curriculum/README.md` | Where do we define what students should learn? | Map of educational decisions, their owners and the evidence behind them. |
| `curriculum/overview.md` | Why this scope and sequence? | Teaching principles, rationale, constraints and unresolved scope decisions. |
| `curriculum/expectations.md` | What proficiency do we expect at entry and by the end? | Entry, proposed minimum and target for each indicator, with links to competency definitions. |
| `curriculum/knowledge.md` | What should students remember or be able to do with a concept? | Generated decisions by concept or principle and action from `knowledge.ncl`, including pending and excluded items. |
| `curriculum/competency-practice.md`, `curriculum/swp-evidence.md` and `curriculum/reviews/` | What informed these choices? | Practice examples, Software Project evidence and dated investigations, each with its original scope. |
| `plans/README.md` | Where can I open or edit a week? | Compact register of all eleven weeks, status, materials and source links. |

### Inside each `design/plans/plan/PLAN-NN/` directory

| File | Instructor question | What belongs here |
| --- | --- | --- |
| `README.md` | What am I teaching this week? | Problem, prerequisites, intended outcomes, timings, main decisions, assessments and links to the other pages. |
| `activities.md` | How do I run the session? | Ordered lecture, lab or defense schedule, demonstrations, student actions, prompts, support, checkpoints and expected observations. |
| `brief.md` | What must be prepared or implemented? | Existing exercise requirements, starting states, fixtures, setup, verification and open implementation questions. |
| `evidence.md` | How does this week support the curriculum? | Detailed assumptions, intent versus scheduled outcomes, operations, teaching roles, exact targets, tools, checks and their sources. |
| `plan.ncl` | Where do I change the plan? | Authored intent, sequence, scope and references to the lecture and lab or defense. Keep imported instructions, private TA guidance and assessment content with their owners. |

A short overview should work during preparation. Its detailed links should open the relevant activity or evidence, even in a partially specified week. Keep Lab 0 setup visible in Week 1 and the defense visible in Week 11.

## Course-wide views

Each page under `design/views/` starts with the decisions a reader can make. Give each finding a week or item, a reason, the limits of the evidence and a link to the relevant record. Use concise summaries and drill down to the weekly pages or the explorer.

| File | Instructor question | Responsibility |
| --- | --- | --- |
| `README.md` | What needs my attention? | Prioritize confirmed problems, review questions and incomplete records separately. Show where to investigate each one. |
| `schedule.md` | How does the course unfold? | One row per week with the problem, lecture, lab or defense, outcomes, checks and dependencies. |
| `readiness.md` | What remains before we can teach a week? | Separate plan completeness, implementation availability, staff review, rehearsal and pilot evidence. Link to `checks.md` for validation procedures. |
| `preparation.md` | Have students had a suitable earlier opportunity before each demand? | Trace direct and indirect requirements, timing, entry assumptions, supplied help, earlier and later opportunities and unresolved order. |
| `progression.md` | Does practice build toward each intended performance? | Compare each knowledge action or exact indicator level with demonstrations, guided and independent practice and checks across weeks. |
| `assessment.md` | What does each check ask, and whose work can it establish? | Compare prompts with targets and preparation. Distinguish individual, sampled and group evidence, assistance, missing checks and demands beyond expectations. Link to the grading rules. |
| `workload.md` | Can students and staff fit the work into the available time? | Show classroom and independent budgets, shared routines, activity load, preparation, marking and defense capacity. Separate measured times, estimates, scenarios and unknowns. |
| `tools.md` | Where do students meet a new tool or reuse one? | Show first recorded exposure, first confirmed use, practice, checks and concentration of new interfaces. Identify setup and staff provisioning separately. |
| `explorer.html` | Where does this item occur, and what else depends on it? | Search across entities, follow a timeline, look up a check or inspect prerequisites and downstream uses. Link back to the source of each claim. |

### Worked example — Week 4 loopback address

At revision `96ed908` the proposed target is recognition. One step requires application, guided practice asks for an explanation and a guided checkpoint asks for recognition. The preparation view asks what came before the application. The progression view distinguishes explanation practice from recognition practice. The assessment view shows what the guided check can establish. The explorer connects those rows to the same source operations. Missing evidence of earlier practice calls for review.

## Shared evidence and meaning

- Keep the existing owners in doc-8, doc-13 and doc-18. Use the wiki for definitions and membership, competency records and `knowledge.ncl` for expectations, plans and their pinned imports for opportunities, and assessment sources for grading. One edit to an authoritative record should update every affected view.
- Reuse the preparation rules in doc-9, the proficiency distinctions in doc-10, the tool derivation in doc-23 and the action-specific relationships in doc-24. Keep broad coverage, exact performance and preparation judgments distinct. An assigned explanation with a known deadline may count for preparation. A wiki link alone earns no teaching credit.
- Preserve identity, source, timing, role, actor, guidance, exact knowledge action or indicator level, decision scope and review status. Count a check or an activity’s minutes once even when it covers several targets. Keep planned and authored evidence separate. Show a reviewed absence only within its reviewed scope. Unknown order, support or coverage stays unknown.
- Keep proposals distinct from adopted expectations and planned opportunities distinct from observed attainment. Incomplete coverage and missing practice are different findings. The reports do not change grading, release approval or thresholds.
- TASK-192 owns the review of preparation evidence, TASK-221 the judgment of proficiency and individual evidence, and TASK-126 the review of the detailed course sequence. Give those reviews working links. This work can proceed with incomplete plans. Coordinate with TASK-165 on wiki identity and TASK-230 on criterion IDs.

## How the explorer gets its data

Use the existing Python and Nickel loaders and analyses. Extend the in-memory SQLite approach in `design/helpers/render/render_competencies.py` so Markdown summaries and the explorer can reuse the same facts and findings. Keep the database ephemeral. Avoid a second set of curriculum rules in the browser.

At build time, export a versioned dataset with stable IDs, relationships, provenance, review states and links. Generate TypeScript types from the export contract and validate the actual data. Keep the JSON compact by recording events and reviewed absences explicitly. At revision `96ed908`, 906 of the 1,060 item-week rows in `curriculum/topic-coverage.md` contain only unknowns. Preserve the ability to inspect unknowns without expanding every combination on screen.

Use Svelte and TypeScript under `design/helpers/explorer/`. Bundle the compiled interface, styling and safely escaped JSON into `design/views/explorer.html`. Pin build dependencies in the course tooling, independently of private lab installations. A downloaded copy must support lookup, filtering and navigation with the network disabled. Opening a separate source document requires access to it. No local server, database, Nickel installation, external assets or runtime data fetches are needed to explore the snapshot.

### What an instructor can do

1. Search by title or ID across concepts, principles, competencies, indicators, levels, tools, weeks, exercises and checks. Use topic membership as a way to find an item. Combine week, role, guidance and review filters. Reset the filters or return to a previous result.
2. Follow one item from introduction through practice, assumptions and assessment. Inspect the exact action, support, source and missing evidence. Retain useful catalogue, problem, pilot, status and evidence searches from `competencies.html`.
3. Start at a check and work back to its preparation, or start at a learning opportunity and inspect later demands that might be affected by a move. Show the reason for each link, including unresolved paths and cycles. A potential dependency alone cannot prove that a proposed change will cause a gap.

### Publication boundary

Assume anyone holding the HTML can read its entire payload. Export only approved public fields and aggregate or omit private assessment details. Keep private prompts, solutions, staff-only rubrics, student data, local paths and secrets out of generated public files. Check the complete artifact with private sentinel values and adversarial text, including a closing script tag. Source links must respect the audience of the page. Keep `design/revision.md` student-facing and independent of instructor-only details.

## Migration and verification

| Current material | Destination and preservation rule |
| --- | --- |
| `curriculum/scope.md`, its template and `curriculum/weeks.md` | Preserve rationale in the overview, ordering in the schedule, budgets in workload and unique Lab 0, Week 7 pilot and exercise guidance with the relevant teaching or delivery material. Retain the status of proposals. |
| `plans/review.md`, `checks.md` | Move weekly findings to readiness. Keep the authored validation procedures and pilot questions in `checks.md`. |
| `coverage.md`, `curriculum/prerequisites.md` | Combine actionable findings in preparation. Preserve the exercise entry rules, operation order, later demands and cited paths in detailed lookups. |
| `curriculum/progression.md`, `curriculum/tools.md` | Keep concise cross-week comparisons in the respective views. Route detailed occurrences to weekly evidence and the explorer. |
| `curriculum/topic-coverage.md`, `curriculum/competencies.html` | Replace exhaustive tables and the existing interactive catalogue after verifying equivalent searches, reviewed gaps, topic membership, competency evidence, professional mappings and pilot links. |
| Weekly `README.md` files and `brief.md` | Preserve the weekly entry points and implementation briefs. Move detailed schedules and evidence to their sibling pages. |
| `assessment/assessment.md`, `revision.md`, `helpers/README.md`, `AGENTS.md` | Keep policy, student revision and author guidance separate. Update navigation, output ownership, regeneration and check commands at the source. |

Compare the same pinned inputs across all eleven weeks before retiring an output. Reconcile identities, counts, guidance, timing, classifications and unresolved cases. Verify links and fragments in both directions, including links from `lectures/lecture-07/README.md` and `assessment/practical-checks.md` in the pinned repositories. Preserve a useful route for any consumer that cannot migrate at the same time. Check regeneration, drift, automated tests, keyboard operation, offline use and the published payload. Record discrepancies and the disposition of each old page.

## Tracked work

[TASK-304](../tasks/task-304%20-%20Organize-instructor-reviews-and-build-the-offline-curriculum-explorer.md) tracks the complete change. Open a task for its full acceptance criteria and source references. The [migration review](../../design/curriculum/reviews/instructor-views.md) records the evidence comparison, the destination of each former report and the updated links from the pinned repositories.

| Task | Outcome | Acceptance summary | Depends on |
| --- | --- | --- | --- |
| [TASK-304.1](../completed/task-304.1%20-%20Share-course-evidence-between-Markdown-reports-and-the-explorer.md) | Share course evidence between Markdown reports and the explorer | Both outputs reuse the same evidence and preserve distinct review rules and counts. | — |
| [TASK-304.2](../completed/task-304.2%20-%20Make-curriculum-intent-and-knowledge-expectations-easy-to-find.md) | Make curriculum intent and knowledge expectations easy to find | The curriculum explains its decisions and generates knowledge targets independently of the schedule. | — |
| [TASK-304.3](../completed/task-304.3%20-%20Split-weekly-teaching-plans-into-overviews-activities-and-evidence.md) | Split weekly teaching plans into overviews, activities and evidence | All eleven plans keep their entry points and briefs and gain linked activity and evidence pages. | TASK-304.1 |
| [TASK-304.4](../completed/task-304.4%20-%20Show-the-course-sequence-in-one-eleven-week-schedule.md) | Show the course sequence in one eleven-week schedule | One derived schedule links each week to its teaching materials, checks and prerequisites. | TASK-304.3 |
| [TASK-304.5](../completed/task-304.5%20-%20Show-what-remains-before-each-week-can-be-taught.md) | Show what remains before each week can be taught | Staff can distinguish missing plans, builds, reviews, rehearsals and pilot evidence. | TASK-304.3 |
| [TASK-304.6](../completed/task-304.6%20-%20Trace-preparation-before-exercise-and-assessment-demands.md) | Trace preparation before exercise and assessment demands | Direct and indirect demands show eligible earlier opportunities, unresolved paths and reviewed gaps. | TASK-304.1 |
| [TASK-304.7](../completed/task-304.7%20-%20Compare-course-expectations-with-scheduled-practice-and-checks.md) | Compare course expectations with scheduled practice and checks | Knowledge actions and indicator levels are compared with actual scheduled opportunities and support. | TASK-304.1, TASK-304.2 |
| [TASK-304.8](../completed/task-304.8%20-%20Show-what-each-assessment-can-establish-about-individual-work.md) | Show what each assessment can establish about individual work | Assessment findings identify the assessed action, prior practice, assistance and limits on individual evidence. | TASK-304.6, TASK-304.7 |
| [TASK-304.9](../completed/task-304.9%20-%20Reconcile-weekly-student-workload-and-staff-capacity.md) | Reconcile weekly student workload and staff capacity | Budgets reconcile for all weeks, with staff capacity and unverified estimates shown separately. | TASK-304.3 |
| [TASK-304.10](../completed/task-304.10%20-%20Show-first-tool-exposure-practice-and-reuse-across-weeks.md) | Show first tool exposure, practice and reuse across weeks | Tool use follows exact performances, with setup, uncertainty and repeat use visible. | TASK-304.1 |
| [TASK-304.11](../completed/task-304.11%20-%20Export-a-typed-public-dataset-for-the-curriculum-explorer.md) | Export a typed public dataset for the curriculum explorer | A versioned, validated export generates TypeScript types and excludes private fields. | TASK-304.1 |
| [TASK-304.12](../completed/task-304.12%20-%20Build-a-self-contained-Svelte-and-TypeScript-explorer.md) | Build a self-contained Svelte and TypeScript explorer | A pinned build produces a single, deterministic HTML file that opens safely offline. | — |
| [TASK-304.13](../completed/task-304.13%20-%20Search-the-curriculum-and-follow-an-item-through-the-course.md) | Search the curriculum and follow an item through the course | Search, filters and linked timelines work offline, including reviewed gaps and unknown weeks. | TASK-304.3, TASK-304.11, TASK-304.12 |
| [TASK-304.14](../completed/task-304.14%20-%20Trace-prerequisite-paths-and-downstream-effects-in-the-explorer.md) | Trace prerequisite paths and downstream effects in the explorer | Instructors can trace a check backward or an activity forward without overstating uncertain links. | TASK-304.8, TASK-304.13 |
| [TASK-304.15](../completed/task-304.15%20-%20Route-instructors-from-course-questions-to-the-right-findings.md) | Route instructors from course questions to the right findings | The Markdown index prioritizes findings and leads to each view without requiring JavaScript. | TASK-304.4, TASK-304.5, TASK-304.8, TASK-304.9, TASK-304.10, TASK-304.14 |
| [TASK-304.16](../completed/task-304.16%20-%20Verify-the-new-views-against-the-existing-course-evidence.md) | Verify the new views against the existing course evidence | Parity, safe publication, keyboard operation, offline use and source links are verified on pinned inputs. | TASK-304.15 |
| [TASK-304.17](../completed/task-304.17%20-%20Retire-superseded-reports-and-update-the-authoring-workflow.md) | Retire superseded reports and update the authoring workflow | Obsolete outputs retire only after all useful evidence, guidance, links and build instructions have a home. | TASK-304.16 |
| [TASK-304.18](../completed/task-304.18%20-%20Retire-the-two-curriculum-compatibility-pages-after-updating-pinned-links.md) | Retire the two temporary compatibility pages | The pinned lecture and assessment guides link directly to the replacement material. | TASK-304.17 |
