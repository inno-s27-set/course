---
id: doc-31
title: Identify course entities with entity-type in Nickel contracts
created_date: '2026-12-31T15:54:07Z'
labels:
  - nickel
---
## What the field means

Use `entity-type` to identify what a course record represents when read outside its parent collection. Keep `id` for identity within the existing scope and `kind` for domain classifications. Two checks can use different assessment methods and still share one entity type.

The defining Nickel contract supplies a default and rejects a conflicting value. Authors need no extra field.

```nickel
entity-type | [| 'Check |] | default = 'Check,
```

> **Example.** A checkpoint check can export `"entity-type": "Check"` alongside `"kind": "Demonstration"`. A quiz question also exports `"entity-type": "Check"` and keeps `"kind": "Quiz"`. Its containing quiz has type `Quiz`.

## Which records qualify

Tag a definition if the model can address it independently, even with a local key or an ID assigned by a schedule. A local ID remains local. An embedded reference carrying someone else's ID does not acquire an identity of its own.

| Definition | Proposed exported value |
| --- | --- |
| Lab and exercise, including scheduled drafts | Lab, Exercise |
| Lecture and locally identified slide | Lecture, Slide |
| Activity owned by a lab or lecture | LabActivity, LectureActivity |
| Operation in an activity or assessment | Operation |
| Quiz and individual check | Quiz, Check |
| Topic, concept, principle, tool and worked example | Topic, Concept, Principle, Tool, Example |
| Competency and indicator level | Competency, IndicatorLevel |

Apply the same test to plans, other named course records and locally keyed children. Document the final mapping with the contracts. Keep the same type across authoring, scheduling and export. Do not create IDs just to qualify a record.

Leave student text groups, guidance, troubleshooting, relationship containers and the current embedded problem untagged. Preserve the existing problem kind. A checkpoint grouping its checks has no separate identity merely because it supplies their scope.

## Validation and export

Follow doc-30. Full definitions expose the field in JSON. Explicitly projected relationships retain their compact IDs, teaching maps and cycle-safe links. Preserve public field selection and instructor-only boundaries. A tag alone never determines whether to expand a reference.

Use the type to select a validator or registry group when a full record is available. Today `Reference` in `design/catalog-contracts.ncl` infers some categories from missing kind or present performance, and `Canonical` in `design/contracts.ncl` defaults a missing kind to competency. Replace those guesses. Keep ID grammar, type and ID agreement, canonical membership, key checks and uniqueness by identity. Paths and ID-only edges can still require ID parsing.

## Evidence of compatibility

Compare representative exports before and after, allowing the new field on definitions. Check local and scheduled identities, conflicting tags, forged references, duplicate aliases and reciprocal links. Confirm unchanged coverage, graph edges and rendered content where affected. The optimization goal is simpler classification. Any claim of faster evaluation needs measurements.
