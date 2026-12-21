---
id: TASK-86
title: Connect pain points, risks and success goals to the SET design model
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T11:36:16Z'
updated_date: '2026-12-21T11:44:01Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/helpers/relationships.md
modified_files:
  - design/pain-points/README.md
  - design/risks/README.md
  - design/threshold-of-success/README.md
  - design/README.md
  - design/constraints/README.md
  - design/course-decisions/README.md
  - design/glossary.md
  - design/helpers/relationships.md
  - design/model.md
ordinal: 47000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The teaching model explains individual performance. Designers also need to trace past experience and possible failures to course choices and evidence of course-wide success.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The glossary and model define PP-NNN, RISK-NNN and TOS-NNN and distinguish them from engineering problems, assumptions, constraints, decisions and individual learning outcomes.
- [x] #2 The relationship reference identifies link ownership and reverse lookups, including links to competencies, checks, delivery evidence and decisions.
- [x] #3 The design index points to record guidance for each type. A worked example connects an observation, risk, response, measurable goal and evidence.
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
1. Read design/AGENTS.md, design/model.md, design/glossary.md and design/helpers/relationships.md alongside the ASM, CON and CDR guides. Preserve the existing account of how students practise and demonstrate competencies. Add a separate section and diagram showing how the course team judges the iteration.
2. Define PP as an experienced difficulty with consequences, RISK as an uncertain event affecting delivery, constraints or goals, and TOS as the minimal set of mandatory SMART goals. One TOS-NNN identifies one goal. Keep its failure and success statements together. Distinguish a student-facing PROB, an uncertain ASM, a binding CON, a chosen CDR and a Backlog action.
3. Link three guides from design/README.md. Use design/pain-points/pp/PP-NNN.md, design/threshold-of-success/tos/TOS-NNN.md and design/risks/risk/RISK-NNN.md. Document stable IDs, index entries, required fields and update rules. Preserve historical observations, evaluate goals per iteration and review live risks at their triggers. Leave population of the catalogues to TASK-87 through TASK-89.
4. Add relationship rows with meaning, source and inverse. PP cites historical sources. TOS cites motivating PPs, relevant CMPs and evidence sources. RISK cites supporting PPs, uncertain ASMs and threatened goals or limits. CDR cites motivating PPs, goals advanced and risks mitigated. CON may cite a PP as rationale only when the actual basis for the limit is stated. Derive reverse lookups and allow many-to-many links without requiring every PP to generate a risk.
5. Show how decisions shape plans, delivery and assessment. Trace a check through observed individual evidence to a cohort measure with a denominator. Distinguish intended evidence from actual results and permit operational measures without a CMP.
6. Work through setup delays, a possible download outage, a cache proposal, CON-007 and CDR-004. Explain what timing records could establish and why a selected response alone cannot establish success. Label hypothetical values and avoid links to future records.
7. Check both directions of each example against the relationship table, verify the diagram and run the design documentation and link checks. Confirm all guides are reachable from the index.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept course evaluation separate from individual assessment. Each goal pairs failure and success so that the two tests cannot drift. Source records own links and readers derive inverses to avoid duplicate maintenance. Reviewed the diagram and traced the example both ways, including the CDR-004 basis for CON-007. All three renderer checks, 39 design tests, ESLint and 199 local link/anchor checks across nine design files passed. Scoped diff check passed. Repository-wide diff check flags unrelated syllabus.md:208. No generated inputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added PP, RISK and TOS definitions, indexed record guides, relationship ownership and a worked example separating delivery timings from individual evidence and cohort results. Design checks passed. TASK-87 through TASK-89 will populate the catalogues. The illustrative targets are hypothetical.
<!-- SECTION:FINAL_SUMMARY:END -->
