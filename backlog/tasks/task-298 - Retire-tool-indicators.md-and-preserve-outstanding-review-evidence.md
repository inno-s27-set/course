---
id: TASK-298
title: Retire tool-indicators.md and preserve outstanding review evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T22:28:48Z'
updated_date: '2026-12-30T09:28:02Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-297
references:
  - design/curriculum/tools.md
  - design/README.md
  - TASK-192
  - TASK-221
  - TASK-291
  - TASK-292
  - design/curriculum/expectations.md
  - design/competencies/README.md
documentation:
  - doc-23
  - doc-22
modified_files:
  - design/README.md
  - design/curriculum/tool-indicators.md
  - >-
    backlog/tasks/task-192 -
    Verify-preparation-evidence-through-assessment-demands-across-weeks.md
  - >-
    backlog/tasks/task-221 -
    Map-SET-proficiency-expectations-to-practice-and-individual-assessment-evidence.md
ordinal: 175000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The catalogue and derived reports should be the maintained sources for tool use. The migration review still holds decisions, untested practice ideas and historical evidence used by TASK-192 and TASK-221. Removing it prematurely would lose the reasons for several gaps.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Account for all 60 historical pairs from d131741, including the 15 without justified levels. Preserve the comparison at an accessible pinned revision or in Backlog, clearly distinguished from live coverage.
- [x] #2 The four deferred procedures, seven pending indicator judgments and proposed practice variants each have a current disposition, rationale and retrievable evidence. Preserve unresolved items and untested timing assumptions without implying adoption or changing grading.
- [x] #3 TASK-192 and TASK-221 point to the surviving preparation and individual evidence sources. Update active guidance and indexes, then remove design/curriculum/tool-indicators.md. The retired tool-procedures.md pilot stays retired.
- [x] #4 Verify current links and anchors, generated reports and tests. No live guidance, renderer or test depends on the retired files. Historical references remain intelligible.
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
1. Verify the pinned comparison and reconcile the earlier proposals with current levels and operations.
2. Preserve outstanding review evidence in Backlog, redirect both follow-up tasks and the design index, and remove the migration review.
3. Check links, historical counts, generated reports and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
### Historical comparison

Run `git show d832ed7c675cd66dd5a5ca2e78fc507859621362:design/curriculum/tool-indicators.md` in the course repository. “Operation review” preserves every former operation, tool, relationship, replacement and reason. The baseline is `git show d131741:design/curriculum/tools.md`. The comparison predates TASK-294–297 and must not be used for current coverage. Keeping the original in Git preserves its context without maintaining a second tool inventory.

Of 60 pairs across 52 operations, 33 retained an interface, five judged supplied or saved evidence, seven were incidental and 15 had no justified level. Here is what became of those 15 by course revision 5de2722. See design/plans/plan/PLAN-NN/README.md for the named operations and design/curriculum/tools.md for derived use.

- Lecture 1 shell-versus-host (three pairs) introduces interpretation. Projected lookup and status alone cannot establish activation, runtime verification or separate stream capture.
- Lab 2.2 trace now practises Git reverse preflight. Lab 3.4 apply-mount-patch still lacks proof that unrelated edits survive. Neither establishes the full patch procedure.
- Lab 4 accounts for six pairs. See the three SSH operations and checkout update below. For inspect-publication-route and redeploy-and-compare, the route and release evidence leaves live publication inspection and deployment technique unspecified. Do not infer Compose proficiency.
- Lecture 7 match-voter-account illustrates the key. join-accounts demonstrates pgAdmin without establishing join multiplicity. Lab 7.2 capture-switch remains open below. Locating the handler requires no specific editor.

### Four earlier deferrals

- `connect-host` entered run-known-revision in TASK-295. Lab 4.1 connect-and-compare-checkout practises Basic SSH connection. A matching commit can hide a wrong host. The sample checks checkout comparison. Seek a second independently verified destination before claiming repeat practice.
- `forward-viewer` stays deferred. Lab 4.2 check-viewer-binding and 4.3 recheck-publication can use the supplied tunnel. Observe a fresh forward with a changed local port and both endpoints verified.
- `update-checkout` stays deferred. Lab 4.3 advance-checkout can reach the correct revision while losing local work. A guided update and changed case with local edits remain unbudgeted. Compare starting and ending revisions and diffs, including preservation or a justified stop.
- `capture-request` stays deferred. Lab 7.2 capture-switch needs the exchange, path, choice, status and response ID. Matching a saved ID bypasses collection. Find earlier guided capture and a changed action among competing requests while protecting the first ten independent minutes.

### Seven pending judgments and untested practice variants

Entry, minimum and target remain pending for all seven in design/curriculum/expectations.md. TASK-192 reviews prior preparation. TASK-221 needs individual evidence under comparable help. No grading change. The pinned “Worked example” gives the full proposals and source links. These substitutions have no measured timings or adoption decision. Count each parent budget once. If a trial crowds out setup recovery, independent attempts or scheduled checks, drop it and record the practice gap.

- `activate-shell` and `verify-runtime` have guided Basic practice in Lab 1.1. Host tools can mask failed activation and a launcher can choose another Python. Within checkout (65 min) and recovery (45 min), compare lookup with the running version on the first vote. Retry from outside the project with host Python available. The runtime practice check leaves independent selection open.
- `capture-process` has guided Basic practice in Lab 1.3 capture (15 min). A later command can overwrite status. Guide the working switch, then let the student adapt the missing-script run and preserve both streams and immediate status.
- `apply-and-reverse-patch` lacks paired index and working-tree evidence. Try a guided staged round trip in Lab 1.3 compare (30 min) and working-tree-only application in Lab 3.4 repair (50 min). Compare both layers before and after each direction, preserving unrelated hunks. A changed reversal still needs a separate trial.
- `change-container` and `inspect-mount` have guided Basic opportunities. Direct Compose control occurs in Lab 3.2 restart-hung-app and 3.3 run-unavailable-control. The database helper can hide the intervention. Supplied readings can suffice for the mount explanation. In Lab 3.3 replacement (35 min), compare restart and replacement and /backup versus /data. In the same 3.4 repair, leave restart versus recreation open and vary records–spare–records at a fixed destination. Record ID, start time, live mount and readback together to distinguish lifecycle from storage.
- `join-records` lacks evidence of predicate choice and per-key counts. Missing and duplicate rows can cancel. In Lecture 7 lookup (20 min), predict a second voter’s matches. In Lab 7.2 join (15 min), after the protected attempt, request the predicate before the hint and check one account per original poll–voter pair across both polls. Saved-row comparison alone cannot establish join construction.

Verified identical sets of 60 operation, tool and relationship triples from the d131741 report and d832ed7 comparison, including all 15 unresolved rows. Checked pending fields in the catalogue, follow-up references, 85 design index links and 26 anchors. Searched live sources including private teaching and assessment checkouts for retired paths. All 495 tests passed across 39 modules, as did 15 renderer drift checks, the wiki build check, ten lab guide checks, the Lab 7 fixture and git diff --check. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired the migration review and redirected the design index and both review tasks to maintained sources. Preserved the 60-pair comparison at d832ed7 and recorded current dispositions and untimed variants here. All 495 tests and report checks passed. TASK-192 retains preparation gaps and TASK-221 retains individual evidence and pending expectation decisions. Grading is unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
