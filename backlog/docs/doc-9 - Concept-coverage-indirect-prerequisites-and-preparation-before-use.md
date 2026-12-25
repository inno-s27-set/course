---
id: doc-9
title: Concept coverage, indirect prerequisites and preparation before use
created_date: '2026-12-25T09:00:51Z'
updated_date: '2026-12-25T09:02:50Z'
labels:
  - curriculum
---
## Questions for the course team

For each concept, where do students first need it, directly or through another item? Was it introduced earlier? Did students have enough preparation for the specific action or assessment? Answer the last two questions separately. Planned opportunities cannot establish mastery.

Use the existing teaching model in design/model.md, exercise prerequisites and topic coverage in design/curriculum/, and the source ownership described in doc-6 and doc-8. This audit supplies evidence for the broader progression review in TASK-126.

## Lifecycle and locations

| Role | Evidence |
| --- | --- |
| Mention | A term appears without requiring understanding. No teaching credit. |
| Introduce | Explain what something means and why it matters. |
| Demonstrate | Model an application. Preserve the distinction from explanation where evidence permits. Existing introduce records can cover either. |
| Practise | Students apply the item. Record guided, independent or unknown support according to who makes the relevant decisions. |
| Assume | Students need prior knowledge at this point. |
| Check | A prompt elicits specific evidence. Count only what the prompt samples. |

Teaching includes explanation, demonstration and supported practice. Record practice and checks as uses, distinguishing an opportunity to learn from a demand for prior knowledge. An explanation can itself assume other concepts.

| Location | Coverage rule |
| --- | --- |
| Wiki | Definitions and examples are available. A link or topic membership alone earns no credit. |
| Explicitly assigned reading | Count the specific explanation or demonstration by the scheduled completion point. Review its prerequisites too. |
| Lecture or lab | Both can introduce and demonstrate. Activities can practise, assume and check. Lab instructions can teach before a later step. |
| Outside class | Finishing a lab continues the same exercise. Quiz revision revisits seen material. Neither creates a separate homework event. |
| Quiz or exam | Check prior learning. Review the reasoning and tools actually demanded. |
| Software Project | Trace expectations the course relies on and the evidence for prior experience. |

## Dependencies and order

Use canonical wiki identities and existing plans, operations, outcomes and checks. Extend Nickel where evidence is missing. Distinguish intrinsic dependencies from requirements of a specific operation with its supplied support. Include concepts, principles, competencies and tools. Never infer every possible prerequisite from a tool name.

> **Example.** Running a supplied curl command may require only terminal use. Choosing the host and published port requires additional networking knowledge. Trace the latter requirement to that operation.

Follow indirect paths transitively, retain a source and reason for each edge, flag cycles and surface uncatalogued prerequisites. Keep activity sequencing separate from knowledge dependencies. Compare each demand against strictly earlier eligible preparation. Preserve exercise entry boundaries and ordered operations. An unordered link cannot prove within-activity order. Respect assessment timing and flag uncertain order.

Record justified entry expectations separately from diagnostic evidence, including its scope and source. Expected knowledge can explain an intentional prerequisite without implying verification.

## Two judgements per demand

Report introduction as earlier, late, missing, assumed on entry or unknown. Show introduced-only and unused items separately. Keep planned and authored evidence distinct. Confirm absence only after review through the demand. Show later mapped teaching even when earlier coverage is unknown.

For preparation, compare the demanded performance with earlier opportunities. Recognition needs exposure, explanation needs a meaningful explanation, and a supplied procedure may be taught immediately before execution. Independent application needs relevant practice. A changed case needs experience making the relevant decisions. Match assessment preparation to what the question asks.

| Advisory severity | Finding |
| --- | --- |
| Error | Required or assessed before introduction without justified entry knowledge, or independently assessed without relevant practice |
| Warning | Independent practice without earlier guided practice, or introduction without use |
| Unknown | Incomplete review, unresolved dependency, unclear support or uncertain chronology prevents judgement |

Keep curriculum findings advisory until mapping completeness is reviewed. Structural validation and generated output drift can be checked separately.

## Evidence and outputs

Audit all eleven weeks against actual lecture materials, assigned passages, lab instructions, starter code, commands, checks, available quiz and exam items, planned assessments and relevant Software Project expectations. Record unavailable evidence and review boundaries. Keep assessment keys private.

Generate design/coverage.md with definitions, location rules, counts, actionable gaps and a complete linked table. Show introduction, demonstration, guided and independent practice, earliest direct and indirect requirements, paths, checks and both judgements. Preserve later gaps even if the first use was covered.

Derive student revision tables from the same evidence. Follow design/assessment/assessment.md for quiz scope. Quiz 1 covers week 1. Later quizzes draw four questions from the preceding week and one from earlier weeks. Show previously encountered material and expected actions without disclosing questions or promising specific items. Track confirmed gaps separately from missing evidence.

## Backlog work

TASK-191 tracks the course-wide audit. Each row below is a subtask.

| Task | Outcome |
| --- | --- |
| TASK-191.1 | Define lifecycle roles, teaching locations and preparation rules |
| TASK-191.2 | Specify contextual prerequisites and entry knowledge in Nickel |
| TASK-191.3 | Trace indirect requirements and evaluate preparation in course order |
| TASK-191.4 | Audit Week 1 prerequisites and preparation for application setup |
| TASK-191.5 | Audit Week 2 prerequisites and preparation for merged poll results |
| TASK-191.6 | Audit Week 3 prerequisites and preparation for container persistence |
| TASK-191.7 | Audit Week 4 prerequisites and preparation for service reachability |
| TASK-191.8 | Audit Week 5 prerequisites and preparation for poll ownership |
| TASK-191.9 | Audit Week 6 prerequisites and preparation for vote response status |
| TASK-191.10 | Audit Week 7 prerequisites and preparation for vote counting |
| TASK-191.11 | Audit Week 8 prerequisites and preparation for CI and test adequacy |
| TASK-191.12 | Audit Week 9 prerequisites and preparation for staging timeouts |
| TASK-191.13 | Audit Week 10 prerequisites and preparation for fault investigation and repair |
| TASK-191.14 | Audit Week 11 prerequisites and preparation for defending a diagnosis |
| TASK-191.15 | Generate the instructor coverage table and gap report |
| TASK-191.16 | Generate weekly student revision tables |
| TASK-191.17 | Test coverage analysis and generated report drift |
| TASK-191.18 | Review course-wide findings and track confirmed curriculum gaps |
