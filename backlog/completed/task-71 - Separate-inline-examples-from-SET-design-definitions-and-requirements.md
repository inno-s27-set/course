---
id: TASK-71
title: Separate inline examples from SET design definitions and requirements
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T05:59:48Z'
updated_date: '2026-12-21T06:05:50Z'
labels: []
dependencies: []
references:
  - design/AGENTS.md
  - design/model.md
  - design/glossary.md
modified_files:
  - design/model.md
  - design/glossary.md
  - design/competencies/README.md
  - design/assessment/assessment.md
  - design/assessment/grading.md
  - design/assessment/exam.md
type: docs
ordinal: 32000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Readers encounter “submission” in the design model without knowing whether it means an attempt in Debugging Gym or work handed in for grading. Similar shifts into vote counting, storage and staffing examples blur where general guidance resumes. Apply the convention in design/AGENTS.md to existing prose. The migration to Lecture Polls belongs to TASK-16.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 In design/model.md and design/glossary.md, definitions and general explanations stand alone, with illustrative scenarios clearly marked from beginning to end.
- [x] #2 Examples that rely on application or pilot vocabulary identify the context and explain unfamiliar terms such as “submission” on first use.
- [x] #3 In design/competencies/README.md and design/assessment/{assessment,grading,exam}.md, illustrative cases and calculations are visibly separate from competency expectations, grading rules and staffing requirements.
- [x] #4 Existing worked examples remain easy to find without redundant labels, links and anchors resolve, and course requirements are unchanged.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Separate definitions and scenarios in the model and glossary, naming the relevant application and defining attempts.
2. Mark illustrative cases and calculations in competencies and assessment while preserving rules, pilot scope and existing headings.
3. Review the diff, validate links and anchors, run design checks and record results.

4. Review example boundaries against the original requirements and linked exercises, correct scope and terminology, and rerun validation.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept existing walkthrough headings and table columns that already distinguish examples. Used separate quoted lines for bold labels so Markdown renders each label with its example and sentence lint passes. Kept pilot scoring, exam minimums and staffing instructions in ordinary prose. Reviewed the six documents against the original requirements. Verified all previous headings and 212 local links including 137 fragments. Prettier, ESLint, git diff --check, three renderer drift checks and 30 design tests passed. No generated inputs changed. External URLs were outside the local link check.

Review restored week 7 checkpoint scope and kept report path exclusions in the deployment rules. The persistence exercise uses a generic saved record because its linked capability is application-independent. Clarified individual coverage and scoring examples. All six target files passed ESLint and Prettier, 212 local links including 137 fragments resolved, previous headings remained, all three drift checks and 30 tests passed. An extra check of design/AGENTS.md found pre-existing table formatting and sentence lint issues outside the six target files.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Separated examples and calculations from definitions, grading rules and staffing guidance across six design documents. Clarified Debugging Gym attempts and preserved course requirements and existing anchors. All 30 design tests, renderer checks, Markdown checks and local link checks passed. The Lecture Polls migration remains with TASK-16.

Review restored requirement boundaries and clarified the persistence and scoring examples. Pre-existing formatting issues in the contributor guide remain outside scope.
<!-- SECTION:FINAL_SUMMARY:END -->
