---
id: TASK-165
title: Use canonical wiki terms throughout course design and coverage
status: In Progress
assignee:
  - '@codex'
created_date: '2026-12-24T11:52:10Z'
updated_date: '2026-12-24T14:58:25Z'
labels:
  - wiki
dependencies:
  - TASK-163
documentation:
  - doc-2
  - doc-6
ordinal: 93000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Parallel definitions in design and the wiki can drift. Move shared vocabulary into the public wiki while keeping learning expectations and teaching evidence in the course.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Existing concept, principle and tool identities and definitions have one canonical owner. Course-only context stays private and wiki links resolve independently.
- [ ] #2 Existing registry keys remain compatible. Concepts use canonical wiki IDs. Course checks report unresolved references and a before-and-after comparison preserves lecture and lab coverage for migrated IDs.
- [ ] #3 Author guidance explains where to add a term and how to trace its teaching roles from course materials, distinguishing assumed knowledge from instruction.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Concept migration first. Reuse existing storage terms and add the remaining definitions and standalone examples to wiki articles. Resolve private course examples against the wiki catalog, retain numbered IDs and flat keys, and verify registry and coverage drift, export, and failure cases. Leave principles and tools for subsequent work.

Route course links to wiki anchors and derive numbered concept bindings from wiki terms. Consolidate private teaching notes and remove duplicate pages. Verify unchanged IDs and coverage.

Use canonical CONCEPT/... IDs in place of numeric concept IDs per user request. Preserve flat Nickel keys and pinned lab link resolution. Compare regenerated coverage and verify invalid references.

Finish principle migration by removing numbered notes, using direct wiki links in lab instructor text and verifying unchanged briefs and coverage.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated CONCEPT-001 through CONCEPT-010 to wiki terms. Reused named volume and bind mount. The course renderer resolves registry references against current articles and keeps numbered IDs, status, context and private examples. Updated author guidance. All 10 wiki tests, six concept tests and ten course-to-wiki anchor checks passed. Isolated pre/post renders with the same labs produced identical design registry, curriculum and plans. Both builds reproduce pre-existing drift in PLAN-007/README.md, curriculum/tools.md and plans/review.md. Principles and tools remain open.

Moved all ten numbered IDs onto wiki concepts. Course registry, topic memberships, coverage and briefs now resolve wiki terms directly. Retained proposed teaching examples in design/topics/concept-examples.md and translated legacy instructor links from pinned labs. Wiki, registry, plan, prerequisite and brief suites passed. Verified 147 wiki links. Isolated scope builds agree after link normalization. Existing Week 7 lab wording drift remains outside this change. Principles and tools remain open.

Replaced all ten numeric course concept IDs with wiki IDs. The course_concept flag selects flat bindings without assigning a second identity. Four old filenames remain in the brief renderer for the pinned labs. Compared scope and prerequisites from both revisions with identical lab inputs. Only the IDs changed. Verified 148 wiki links. Preserved the existing Week 7 wording drift.

Removed numbered principle notes and brief link translation. Labs commit 712b808 uses wiki anchors directly. Updated public examples and regenerated Week 3 and 4 review fingerprints. Briefs, registry and coverage remain unchanged. All 11 wiki and 118 design tests passed, along with renderer checks, student export and 242 anchor checks. Labs commit remains local. Tool migration remains separate.
<!-- SECTION:NOTES:END -->
