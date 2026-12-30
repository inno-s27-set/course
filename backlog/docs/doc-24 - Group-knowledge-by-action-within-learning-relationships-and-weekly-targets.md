---
id: doc-24
title: Group knowledge by action within learning relationships and weekly targets
created_date: '2026-12-30T09:55:55Z'
updated_date: '2026-12-30T09:56:57Z'
labels:
  - design
  - curriculum
---
## What students practise

A student predicts the tally after Ana changes her vote. Another student explains why the previous choice no longer counts. Both use the principle that the latest accepted update determines the current value. Practising the prediction prepares students to apply the rule. We still need to ask for a reason to give them practice explaining it.

Record the learning relationship and the performance together. The relationship tells us why the operation uses the target. The performance tells us what the student contributes. For knowledge, the performance is a concept or principle paired with an action. For a competency, it is an exact indicator level. The same work can support both claims when the expected response warrants each one.

This is the agreed direction for operation and weekly plan authoring. It revises the syntax in doc-12, doc-15 and doc-19. Keep the competency and tool rules from doc-23. During migration, consult `design/operations.md` and the checked-in contracts for the syntax accepted by each revision.

## Where to put the target

| Field | What the author claims | Knowledge form |
| --- | --- | --- |
| `requires` | Students need this performance to follow or complete the step. It earns no teaching credit. | `knowledge.<action>` |
| `introduces` | Instruction or discovery exposes students to an item. | `knowledge` list |
| `practises` | Students attempt the performance, including a first guided attempt. | `knowledge.<action>` |
| `assesses` | The expected response lets an instructor judge the performance under the stated conditions. | `knowledge.<action>` |
| `inputs.assumed` | Staff accept the performance on entry to the week. | `knowledge.<action>` |
| `outcomes.expected` | Students should be able to perform it by the end of the week. | `knowledge.<action>` |

Use `recognize` to identify an instance or select a match, `recall` to retrieve something without seeing the answer, `explain` to give a reason or relationship in the student's own words and `apply` to make a prediction or decision in a case. These actions are independent. A printed rule can support application while leaving recall untested. Practice can target any of the four actions.

Group direct references from `r.concepts` and `r.principles` together under the appropriate action. Use `levels` alongside `knowledge` in all six places, including weekly intent where it replaces `competencies`. Omit unused groups. Remove the separate operation-level `knowledge` annotation and the `concepts` and `principles` lists on relationships. The registry still distinguishes the two kinds of item.

## Worked example — Week 7

The following excerpts describe separate steps. An instructor explains a composite key. Students then mark the affected row and justify their choice. The instructor's `action`, `result` and `observations` describe the demonstration. Only the student step supplies practice.

```nickel
# Staff demonstration
introduces.knowledge = [r.concepts.composite-key],

# Separate student operation
practises.knowledge.apply = [r.concepts.composite-key],
practises.knowledge.explain = [r.concepts.composite-key],
```

In Lab 7, `predict-switch-counts` practises applying the latest update rule. Later, `identify-latest` requires applying it while the exercise focuses on diagnosis. The `explain-counts` checkpoint asks for a reason. Keep those three claims separate.

A different exercise could require students to recall a rule from memory while teaching them to use it in a new case. These two fields can belong to one operation.

```nickel
requires.knowledge.recall = [r.principles.latest-accepted-update],
practises.knowledge.apply = [r.principles.latest-accepted-update],
```

## Worked example — Lab 3 checkpoint

In `mount-demo`, the student predicts the result of mounting a different empty volume at the same path. The next step asks for an explanation using the mount source and destination. Here are the target fields of the two solution operations.

```nickel
predict = {
  requires = {},
  assesses.knowledge.apply = [r.principles.replacement-reuses-mounted-data],
  # action and result omitted
},
inspect-mount = {
  requires = {},
  assesses = {
    knowledge.explain = [
      r.concepts.named-volume,
      r.principles.replacement-reuses-mounted-data,
    ],
    levels = [
      r.competencies.recover-service.indicators.map-write.levels.basic,
      r.competencies.diagnose-discrepancy.indicators.explain-mechanism.levels.basic,
    ],
  },
  # action and result omitted
},
```

Keep both actions and their source steps. Count one check. A supplied inspection command leaves independent probe selection open. Individual attainment still requires a student response and a record of help.

## Weekly intent

The Week 7 plan can state its targets independently of scheduled opportunities.

```nickel
outcomes.expected = {
  knowledge.apply = [
    r.principles.latest-accepted-update,
    r.principles.moving-preserves-total,
  ],
  levels = [r.competencies.inspect-stored-state.indicators.compare-rows.levels.intermediate],
  # scope omitted
},
```

Keep `scope`, `inputs.assumed.background` and weekly `tools`. An omitted category stays undecided. Use `knowledge = {}` or `levels = []` for a deliberate empty weekly category. Preserve plan and activity ordering dependencies. The course-wide decisions in `design/curriculum/knowledge.ncl` remain organized by item, including proposed, pending and excluded expectations.

## Validation and evidence

- Resolve aliases before comparing targets. Within an operation reject a repeated (item, action) pair, including one shared by `requires` and `practises` or `assesses`. Allow different actions on the same item. Keep exact levels unique across relationships, allowing different levels on the same indicator.
- Introductions carry no student action. Keep a demonstration and a student attempt in separate operations. Preserve the existing actor rules, `requires = {}`, supporting `practises = {}` and the private quiz exception for an empty `assesses` with a justified `review-gap`.
- Keep actions attached to their relationship through export, collection and reporting. A lookup by item alone would wrongly credit recall as practice in the example above. Match performance separately from guidance, changed cases and timing. Keep broad teaching links and preparation classifications distinct from exact action evidence.
- Compare the migrated schedule with course revision `fb1299e` and its pinned materials. Check each operation, relationship, item, action and level. Explain changed claims. At that revision the progression review shows unresolved actions for loopback in `explain-destinations` and composite keys in `join-accounts` and `group-filtered-choices`. Review the actual instructions and supplied help. Document unsupported or unresolved claims and their sources without inventing an action. Retain genuine gaps for TASK-192 and TASK-221.
- Preserve activity minutes, scoring, sampling, eligibility, guidance and assessment privacy. Each check contributes once even when several operations or actions support a target. No change to grading, proficiency thresholds or the wiki catalogue follows from this syntax.

## Tracked work

| Task | Outcome | Depends on |
| --- | --- | --- |
| TASK-299 | Keep knowledge actions with their operation relationships | — |
| TASK-300 | Group weekly knowledge targets by action and use exact levels | TASK-299 |
| TASK-301 | Migrate lecture, lab and checkpoint knowledge targets | TASK-299 |
| TASK-302 | Migrate knowledge prerequisites and assessments in private quizzes | TASK-299 |
| TASK-303 | Retire legacy knowledge annotations and verify course evidence | TASK-300, TASK-301, TASK-302 |

The weekly, teaching and private quiz migrations can proceed independently once the shared contracts and evidence collectors support the new form. Retire the previous syntax when all three sources have moved.
