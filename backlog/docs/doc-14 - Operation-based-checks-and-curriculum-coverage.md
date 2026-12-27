---
id: doc-14
title: Operation-based checks and curriculum coverage
created_date: '2026-12-27T16:47:13Z'
updated_date: '2026-12-27T18:35:39Z'
labels:
  - design
  - assessment
---
## Goal

Describe each check as an assessment activity. A reviewer should be able to see what the student must establish, one way to do it, and which operation reveals each learning objective. Authors maintain these facts once. Reports derive coverage from the same records.

## Check contract

For exercise and quiz checks, keep stable check keys, scoped IDs and display order. Each check has a format (`kind`), a multiline student-facing `prompt`, overall acceptance criteria (`expected`, formerly `evidence`), `guidance` and a nonempty ordered sequence of keyed operations. For artifact inspection, describe the work evidenced by the artifact and distinguish it from what a reviewer can actually observe. Preserve unknown guidance explicitly where necessary.

Use Nickel variants `'Demonstration`, `'OralExplanation`, `'WrittenResponse`, `'ArtifactInspection` and `'Quiz`. Draft status, sampling, grading and the subject of a demonstration are separate from format. Preserve those facts in their owning context.

Optional `ta-instructions` describes how to administer the check, replacing check-level `support`. A `hint` is assistance available on request. Optional `limitations` replaces `limit` and states what the observations cannot establish. Only publish student-facing content. Inherit software capabilities from the exercise. Quiz questions may specify software needs or explain why none are needed.

## Operations and objectives

Use the existing `operation-order` and `operation` convention. The sequence documents one valid solution. Accept other methods, tools and orders that meet `expected`. A step's `result` is the observable outcome of that method. Avoid grading incidental steps or treating analysis as tool use.

| Operation field | Meaning |
| --- | --- |
| `action`, `result` | What the student does and what follows. Allow reasoning, explanations and observable artifacts. |
| `requires` | Additional prerequisites assumed without being targeted. Do not repeat targets here. |
| `knowledge` | Array of records with a concept or principle reference in `item` and distinct, nonempty `actions` drawn from recognize, recall, explain and apply. Reject duplicate items by resolved ID. |
| `competencies` | Registry references to indicator levels practised in student activities or assessed in checks. Preserve introductions, staff demonstrations and assumptions separately. |
| `tools` | Tools used in this solution. Use alone establishes no tool proficiency. Preserve explicit tool assessment where it exists. |

Use direct registry references in authored Nickel. Resolve IDs for exports and analysis. No ID-keyed knowledge maps, duplicated `items`, check-level `assesses` or per-item role wrappers. Derive preparation demands for assessed targets. Report missing mappings without inventing objectives. A mandatory minimum objective count remains undecided.

## Example from Lab 04, Exercise 03

Illustrative excerpt for `route-demo`. Keep the original check ID. Ask students to explain the original three results, demonstrate the repaired route and event, then choose a next check for a laptop-only failure. Accept justified alternatives that establish those outcomes.

```nickel
operation-order = ["explain-results", "verify-route", "match-event", "diagnose"],
operation = {
  explain-results = {
    action = "Identify each client and explain the three initial results.",
    result = "Only VM loopback succeeds because the original publication excludes the assigned IP.",
    knowledge = [
      { item = r.concepts.loopback-address, actions = ["recognize"] },
      { item = r.concepts.published-port, actions = ["explain"] },
      { item = r.principles.loopback-only-publication, actions = ["explain"] },
    ],
  },
  verify-route = {
    action = "Show both repaired bindings and request the poll directly from the laptop.",
    result = "Both bindings are present and the response identifies the expected poll.",
    tools = [r.tools.curl],
  },
  match-event = {
    action = "Locate the corresponding application event.",
    result = "Time, path and status match the fresh request.",
    tools = [r.tools.openobserve],
    competencies = [r.competencies.trace-behavior.indicators.match-events.levels.basic],
  },
  diagnose = {
    action = "Choose a next check if only the laptop fails and the VM reaches its assigned IP.",
    result = "VM success rules out loopback alone. The student justifies a network path or access check.",
    knowledge = [
      { item = r.principles.loopback-only-publication, actions = ["apply"] },
    ],
    competencies = [r.competencies.localize-reachability-failure.indicators.compare-probes.levels.basic],
  },
},
```

Supply the host diagram and prepared event view. A working SSH tunnel cannot prove direct access. The hypothetical failure tests transfer to a different situation. Applying a patch does not establish transfer. Remove the blanket check flag `changed-case` and retain the actual scenario in the relevant operation.

## Migration boundaries

- Only exercises and quizzes define checks. Keep draft and implemented exercise checkpoints and individual quiz questions. Delete all other check definitions without moving them to another owner. Remove dangling references and exclude deleted checks from coverage.
- Weekly plans may schedule and link to quizzes. Count each question once. Preserve quiz week, timing, sampling and level information. Keep independently specified grading rules, including Lab 07 submission criteria, in their existing context.
- Delete `teaching-evidence` unconditionally from every course source, contract, fixture and consumer. Discard all entries, including unique annotations. Do not redistribute, translate, reconstruct, archive or reconcile their contents. This rule takes precedence over preservation requirements elsewhere in this document.
- Derive coverage solely from the remaining course structure and independently authored objectives. Gaps and reduced coverage caused by deletion are expected. No parity check or annotation inventory is required.
- Retain valid references to exercise and quiz checks in exam, lecture, project, lab and weekly sources. Keep unrelated evidence, outcome criteria, activity support and human review judgments intact. Preserve explicit introductions and prerequisite links across shared activity contracts.
- Verify Nickel exports, Python validation, curriculum indexes, coverage, progression, implementation briefs, TA materials, student pages and author guidance. Verify check identities and results against the remaining sources and reject stale syntax once migration is complete. Coordinate the labs submodule and course references.

Related history includes TASK-237, TASK-244, TASK-246 and TASK-248. The migration should preserve the identities and traceability of surviving checks while simplifying authoring.
