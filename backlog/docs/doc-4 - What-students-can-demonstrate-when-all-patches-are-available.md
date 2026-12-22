---
id: doc-4
title: What students can demonstrate when all patches are available
created_date: '2026-12-22T14:45:45Z'
labels:
  - curriculum
  - assessment
---
## Scope

Assume students already know the working implementation, fault-inducing changes and every candidate repair in all labs, including the supervised investigation and defense. They may read the diffs at any time. An invitation to investigate before looking is optional practice. Neither compliance nor novelty is a grading condition. Existing supervision and assistance rules still apply.

This brief guides revisions to the course design. Where earlier plans assume an unseen incident, use this assumption for future work. Preserve the history of earlier decisions.

## Evidence and limits

| Performance | Evidence to ask for | Limit |
| --- | --- | --- |
| Reproduction and tracing | Repeat the failure and a nearby working case. Match observations across a boundary for the same input. | A supplied trace cannot establish independent choice of what to inspect. |
| Diagnosis (CMP-003) | Give two explanations consistent with the symptom alone. Predict a different observation under each, collect evidence and explain the mechanism and comparison case. | Knowing the cause is allowed. No claim of unaided discovery, original hypotheses or a particular order of thought. |
| Source navigation (CMP-015) | Follow the action to the responsible operation and explain its role. For independent location, ask about a related responsibility outside the supplied diff and observe the search. | Naming a changed line gives no evidence of finding it unaided. |
| Repair evaluation (CMP-004) | Predict candidate behavior, test from equivalent states and justify each verdict against mandatory criteria. Verify the chosen repair on both cases. | Recognizing a reversal alone cannot establish compliance. A correct repair may be an inverse. |
| Check adequacy (CMP-006) | Show a violation the supplied check accepts, then adapt a check to distinguish the candidates and state what remains untested. | Passing a known example leaves other inputs open. |

Keep claims about observed execution, SQL interpretation, code behavior, deployment identity and reconciliation when the evidence supports them. Record which decisions the materials or a hint supplied. A supervised demonstration supports claims about the decisions observed in that session. It cannot establish independent authorship or rule out rehearsal.

## Prompts for reports and defense

- Which two explanations fit the reported symptom? What would each predict, and what evidence would make you reconsider?
- Which requirement separates the candidates? Which input exposes the difference? What did each return from the same starting state?
- During the defense, change an input, requirement or observation while keeping all patches available. Ask for reasoned predictions for both repairs before execution. Observe the student choose and interpret a check. Record supplied hints separately.

## Worked example for Lecture Polls

Poll 17 reports A/B of 2/0 after Ana switches to B. A lost write predicts Ana still has A. A tally error predicts a stored B. Ben should retain A in either case. Explain which records distinguish these mechanisms and why the total cannot. If both repairs give 1/1 for the switch, try two B votes and compare each result with the per-choice rule. Keep poll 18 as a control.

## Delivery and coordination

Make the working source, fault changes and candidate repairs available together. Preserve student edits when restoring comparable scenarios. Keep staff judgments, grading notes and private history separate. This assumption does not require a particular script, patch order or number of qualifying repairs.

Use the existing Week 7 rehearsal (TASK-116), exam planning (TASK-124 and TASK-125), supervised pilot (TASK-95) and marking calibration (TASK-98) to validate the revised guidance. Lab 07 has a separate local TASK-12 for student documentation.
