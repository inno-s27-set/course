---
id: TASK-293
title: Declare wiki tools on every competency level
status: To Do
assignee: []
created_date: '2026-12-29T22:28:02Z'
labels:
  - design
  - curriculum
dependencies: []
references:
  - design/competencies/competency.ncl
  - design/competencies/cmp
  - wiki/registry.ncl
  - design/contracts.ncl
  - design/helpers/render/render_competency_records.py
  - design/helpers/plans.py
  - TASK-292
documentation:
  - doc-23
  - doc-10
ordinal: 170000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current catalogue stores tool IDs on a few indicators and applies the same classification to every level. Authors need each performance to specify the interfaces it actually uses, including an explicit empty list for reasoning over supplied material. See doc-23 for the agreed model after TASK-292.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every Basic, Intermediate and Advanced record explicitly declares tools. All listed tools apply together. An empty list denotes a tool-free performance. No defaults, inherited tools, alternatives or required/optional categories are used.
- [ ] #2 Authors use direct wiki locators such as topics.devshell.tools.nix and topics."containers/storage".tools.docker-compose. Validation rejects missing lists, raw IDs, duplicate tools, non-tools and tools outside the course. Exports retain canonical IDs and the registry can be rebuilt from the wiki.
- [ ] #3 Catalogue wording and evidence justify each tool list. Review all seven former intrinsic or examples declarations, including change-container, without assuming that all examples are needed together. Distinguish different procedures where the evidence warrants it.
- [ ] #4 Generated competency records expose each level’s tools. Tests cover different lists across levels, multiple tools, explicit empty lists and invalid references. Existing operation sources remain readable during migration and the impact on current reports is recorded.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
