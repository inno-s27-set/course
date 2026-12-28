---
id: TASK-272
title: Migrate course operations and retire the competencies field
status: To Do
assignee: []
created_date: '2026-12-28T11:28:28Z'
updated_date: '2026-12-28T11:35:58Z'
labels: []
dependencies:
  - TASK-271
references:
  - design/model.md
  - labs/lab-07/lab/exercises/exercise-01/exercise.ncl
documentation:
  - doc-19
ordinal: 167000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once explicit relationships are supported, authors should have one syntax across lectures, labs and checks. A blanket rename would misclassify assumptions, introductions and assessments. Preserve unrelated competency catalogues and references.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All authored operations, fixtures and examples use requires for assumed levels, introduces for introductions, practises for practice and assesses for check targets. Include Lab 7 start-and-launch as a worked example.
- [ ] #2 Before and after comparisons preserve prerequisite, introduction, practice, guidance and assessment evidence by operation and exact level. Any intentional differences are documented and reviewed.
- [ ] #3 Legacy competencies on operations fails validation after migration. Course validation, report generation and relevant tests pass with updated documentation.
- [ ] #4 Every migrated LearningOperation and AssessmentOperation explicitly states requires and at least one nonempty target relationship valid for its context. The final validators reject omissions even on operations without competencies.
- [ ] #5 Review prerequisite-only steps such as Lab 7 locate-handler and knowledge-only or tool-only operations. Preserve their actual demands and evidence without inventing teaching or assessment credit. Document any regrouping.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
