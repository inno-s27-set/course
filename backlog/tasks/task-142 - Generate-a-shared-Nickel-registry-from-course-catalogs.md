---
id: TASK-142
title: Generate a shared Nickel registry from course catalogs
status: To Do
assignee: []
created_date: '2026-12-22T21:48:48Z'
updated_date: '2026-12-22T21:56:06Z'
labels:
  - curriculum
  - nickel
dependencies: []
references:
  - design/concepts/README.md
  - lectures/lecture-07/lecture.ncl
documentation:
  - doc-6
ordinal: 99000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors need readable references across independent labs and lectures while reports and links depend on stable numeric IDs. Instructors already check out lab repositories under the course.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Course catalogs supply stable symbolic keys for concepts, principles, operations, tools and competencies. Renaming a display title preserves the key and numeric ID.
- [ ] #2 The generated course registry exports canonical IDs such as CONCEPT-009 through readable Nickel bindings. Duplicate keys within a namespace, dangling IDs and stale output fail validation.
- [ ] #3 A lecture and a nested lab fixture resolve the same binding via relative imports in the course checkout. Document regeneration and instructor checkout requirements without a reverse submodule or separate release.
- [ ] #4 The TOOL catalog and registry include stack components alongside directly operated tools. Update the catalog inclusion rule and classify FastAPI as a framework, PostgreSQL as a DBMS and psql as a CLI.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
