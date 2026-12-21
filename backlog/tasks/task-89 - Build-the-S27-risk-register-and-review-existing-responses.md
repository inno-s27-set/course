---
id: TASK-89
title: Build the S27 risk register and review existing responses
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T11:36:48Z'
updated_date: '2026-12-21T12:37:20Z'
labels: []
dependencies:
  - TASK-88
references:
  - external/team-OK-itpd/docs/risks.md
  - design/course-decisions/README.md
  - design/constraints/README.md
modified_files:
  - design/course-decisions/cdr/CDR-001.md
  - design/course-decisions/cdr/CDR-002.md
  - design/course-decisions/cdr/CDR-003.md
  - design/course-decisions/cdr/CDR-004.md
  - design/course-decisions/cdr/CDR-005.md
  - design/course-decisions/cdr/CDR-006.md
  - design/course-decisions/cdr/CDR-007.md
  - design/course-decisions/cdr/CDR-008.md
  - design/course-decisions/cdr/CDR-009.md
  - design/risks/README.md
  - design/risks/risk/RISK-001.md
  - design/risks/risk/RISK-002.md
  - design/risks/risk/RISK-003.md
  - design/risks/risk/RISK-004.md
  - design/risks/risk/RISK-005.md
  - design/risks/risk/RISK-006.md
  - design/risks/risk/RISK-007.md
  - design/risks/risk/RISK-008.md
  - design/risks/risk/RISK-009.md
  - design/risks/risk/RISK-010.md
  - design/risks/risk/RISK-011.md
  - design/risks/risk/RISK-012.md
  - design/risks/risk/RISK-013.md
  - design/risks/risk/RISK-014.md
  - design/risks/risk/RISK-015.md
  - design/risks/risk/RISK-016.md
  - design/risks/risk/RISK-017.md
  - design/risks/risk/RISK-018.md
  - design/risks/risk/RISK-019.md
  - design/risks/risk/RISK-020.md
ordinal: 50000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Review the current design for ways course goals, delivery or compliance could fail. Include new risks such as individual defense capacity alongside concerns from the previous iteration. A selected response can still leave significant exposure.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The review accounts for every TOS goal and retrospective risk candidate, including risks introduced by current decisions, with reasons for exclusions.
- [x] #2 Each RISK states cause, uncertain event, consequence, affected goals or constraints, relevant PPs and assumptions, and the basis for likelihood and impact.
- [x] #3 Each risk records status, trigger, review window, owner or ownership gap, mitigation, contingency and how to verify the response.
- [x] #4 Relevant decisions link to the goals they advance and risks they address. Remaining mitigation, ownership and evidence gaps link to existing or newly created Backlog tasks without duplication.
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
1. Read the Team OK risk register, TASK-87 source mapping, TASK-88 goals, design/checks.md, assumptions, constraints and current CDRs. For every goal ask what could prevent achievement and what could prevent verification. Review delivery and safety obligations even when no TOS goal covers them. Track candidates, exclusions and merged risks in a coverage table.
2. Examine setup time lost to downloads, inconsistent environments, WSL performance or poor recovery. Review agent access and personal file safety separately. Consider weak system understanding, forgotten tool purposes, unequal participation, ambiguous questions, variant reuse and grading workload. Include new risks from lab 10 timing, submission retrieval, lab 11 defense capacity and missing evidence. Treat these as prompts pending review.
3. Write each distinct RISK-NNN as cause, uncertain event and consequence. Split events with different triggers, owners or responses. Cite relevant PPs and ASMs and identify the threatened goal, delivery obligation or constraint. Define qualitative likelihood and impact levels, justify ratings with evidence and flag uncertainty where evidence is thin.
4. Give each record a status, responsible role or explicit ownership gap, review window, observable trigger, preventive action, fallback after the trigger, verification method and remaining exposure. Index risks by status and importance. Separate proposed responses, adopted decisions and observed effectiveness.
5. Trace representative responses through existing records. Compare a concurrent cold-start rehearsal and fallback with CON-007 and CDR-004. Check CON-018 against timed beginner work without AI, including any time disadvantage. Compare CON-019 and CDR-007 with the defense schedule assuming no early volunteers. Check TASK-25 before proposing overlapping staffing work.
6. Update CDR links to risks mitigated and goals advanced where the rationale supports them. For each response state what observation would justify revisiting the decision. Identify mitigation, contingency, evidence collection and owner gaps. Search active and historical Backlog records before linking or creating focused follow-ups with measurable completion criteria.
7. Reconcile every goal and retrospective candidate against the register. Trace one risk from source to response, trigger, fallback and verification and one new risk with no historical PP. Check that untested mitigation leaves uncertainty visible, verify reverse lookups and run documentation and link checks.

8. Review the staged register against the source links and follow-up criteria. Correct gaps in coverage, distinguish simulated and observed evidence and validate the revised records.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From TASK-88 review: Check whether setup delays or interruptions displace the 100 minutes of investigation in labs 2–9, including students who never finish setup. No readiness cutoff was adopted. Review full-group defense trials for equivalent prompts, hint recording, TA agreement and recovery slots. Confirm who can reconcile enrollment, withdrawals, attempts and grades under retention rules and test that reconciliation before adopting the goals.

Reviewed the retrospective mapping, both proposed goals, all nine decisions and active, archived and completed tasks. TASK-25 covers formative scheduling only. TASK-24 designed the grading pilot and TASK-77 documented variant preparation. The register will track trials separately and leave policy and staffing decisions open.

The S27 index maps both proposed goals, 16 reports and three prospective concerns. Split concurrent downloads from individual runtime problems and staging recovery because their fallbacks differ. PP-001 leads through RISK-001 to CDR-004 and TASK-90. The response tests cache misses and counts non-starters. RISK-016 arises from the new defense schedule with no historical incident. At eight minutes plus a 30-minute reserve, seven students need extra capacity. TASK-97 tests that separately from TASK-25. Proposed roles and the January 11 review are unconfirmed.

ESLint, Prettier and scoped git diff --check passed. A local audit resolved 286 Markdown links and anchors, checked risk fields, source coverage, decision links and follow-up references. Default Python lacked PyYAML. All three renderer drift checks and 39 tests passed in nix develop. No live pilots or external link checks were run.

Review found missing goal links and a gap between TASK-25 scheduling simulations and observed practice. TASK-93 now measures waits and visits during beginner trials. TASK-90, TASK-97, TASK-98 and TASK-99 specify recovery, staffing, guided participation and privacy checks. Clarified the submission clock and grade cutoff. Verified 296 local links and anchors, both goal mappings, all 16 historical records and TASK-90 through TASK-99 references. ESLint, Prettier, scoped whitespace checks, three renderer checks and 39 tests passed. Live trials and external links remain unverified.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the S27 register with 20 open risks and reviewed all nine CDRs against the two proposed goals. Verified coverage, links, formatting, generated output and 39 tests. TASK-25 and TASK-90 through TASK-99 track the remaining trials, ownership and policy checks. No pilot result, goal adoption or staffing commitment is implied.
<!-- SECTION:FINAL_SUMMARY:END -->
