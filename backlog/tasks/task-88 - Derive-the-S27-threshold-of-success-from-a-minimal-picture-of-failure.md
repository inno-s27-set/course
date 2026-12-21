---
id: TASK-88
title: Derive the S27 threshold of success from a minimal picture of failure
status: To Do
assignee: []
created_date: '2026-12-21T11:36:37Z'
updated_date: '2026-12-21T11:39:28Z'
labels: []
dependencies:
  - TASK-87
references:
  - external/main.md
  - external/team-OK-itpd/docs/threshold-of-success.md
  - design/curriculum/overview.md
ordinal: 49000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Define when the course as a whole succeeds. Use Team OK’s paired failure and success statements and evidence measures as an example. The earlier pass rate, tool retention and setup targets are candidates requiring review against the current course purpose and time budget.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each failure would independently make S27 unsuccessful. Each has a success statement explaining what would avert it and a corresponding SMART goal.
- [ ] #2 Every retained goal explains why missing it alone is unacceptable. The review accounts for all three earlier targets and separates operational indicators from essential goals.
- [ ] #3 Each goal specifies population, measure, justified target, deadline, evidence source and handling of missing observations, linking relevant PPs and competencies or delivery records.
- [ ] #4 The course succeeds only when every goal is met. A missed goal establishes failure and insufficient evidence leaves a goal unverified. Proposed thresholds are distinguished from agreed ones.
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
1. Read the SET purpose, SWP expectations, competency catalogue, assessment design, delivery limits and TASK-87 observations. Compare external/main.md with Team OK’s docs/threshold-of-success.md, including the evidence reconciliation. Borrow the paired statements and verification approach. Keep the SET deadlines and thresholds independently justified.
2. Describe the smallest set of unacceptable end states in plain language before choosing metrics. Consider students unable to investigate independently, practice displaced by setup, and assessment that cannot establish individual achievement. Include failures introduced by S27. Merge overlapping failures and distinguish a failure from its possible causes.
3. For each failure, list ways to avert it and the observable result those approaches should produce. Pair the failure with a positive success statement. Keep particular remedies such as a cache or a repeated quiz question in decisions or plans. Ask whether missing this result alone would make the course unsuccessful if everything else went well. Record the reasoning for retaining, combining or demoting each candidate.
4. Review the three original targets explicitly. For the 85% course pass rate define the cohort and treatment of withdrawals and retakes, and test whether passing establishes the intended learning. For at least 85% matching more than 80% of tools to purposes, preserve the strict inequality and distinguish recall from independent tool selection. For median setup under two academic hours per lab, compare CON-007 and CDR-004 with the time left for investigation and students hidden by a median.
5. Work through two provisional alternatives. Tool selection could use independent goal-based scenarios with equivalent valid tools and scoring guidance. Setup could measure at least 90% of attendees ready within 15 minutes after the quiz in each of labs 2–9, counting failed setups in the denominator. These figures are illustrative. If practice remains adequate despite slower setup, consider setup an operational indicator. Record the evidence needed to justify feasibility and any change in what is measured.
6. Write each retained TOS record with its paired statements, SMART goal, rationale, population, numerator and denominator or statistic, deadline, data source, collection responsibility and treatment of absences, missing records and repeated attempts. Link relevant PPs, competencies, checks and delivery records. Separate proposed versus agreed targets from evaluation status and list gaps in evidence collection for TASK-89.
7. Test the evaluation rule with illustrative cases. All met means success. Any missed goal means failure even if others are unverified. Otherwise incomplete evidence leaves success unverified. Check exact boundary values, missing observations and per-lab versus pooled results. Verify minimality, evidence availability, index links and documentation checks.
<!-- SECTION:PLAN:END -->
