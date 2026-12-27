---
id: doc-17
title: Derive tool practice and assessment from operations
created_date: '2026-12-27T22:37:18Z'
labels:
  - design
  - curriculum
  - assessment
---
## Purpose

Weekly outcomes say what students should learn. Operations identify where they work with tools and which skills they practise or demonstrate. Coverage and preparation reports need the operation, its timing and the help available to distinguish earlier guided practice from later independent demands. A planned opportunity says nothing about individual attainment.

This proposal extends doc-14. It replaces the flat tool list on operations and the check-wide tested-tools field. It leaves solution inventories, lab stacks, staff tools and expected outcomes separate.

## Authoring rule

Ask what the learner is supposed to get better at, or what the reviewer evaluates. If a supplied command merely exposes an application result, its tool supports the task. If learners must construct, repeat or interpret a tool procedure as a learning goal, target the tool. Supplied commands can still support guided practice.

For example, Lab 01 EX-01 recover asks students to reactivate the shell. The Docker probe only records availability.

```nickel
tools = {
  supporting = [r.tools.terminal-and-shell, r.tools.python-interpreter, r.tools.docker],
  targeted = [r.tools.nix],
},
```

Both lists use registered tool references. Each tool appears once per operation. Their union gives the tool inventory. A tool can change roles across operations.

| Context | Supporting | Targeted |
| --- | --- | --- |
| Introduction or staff demonstration | Mention | Demonstration |
| Guided or independent student action | Use only | Planned practice with the actual guidance |
| Checkpoint or quiz operation | Use only | Explicit tool assessment |

An assumption alone earns no practice credit. Preserve existing assessment eligibility rules. On checks that require tool declarations, an explicit empty target list means no tool assessed. Missing information must remain visible as unknown. Aggregate distinct targets for check summaries while retaining each operation as evidence. In Lab 03 EX-02 the retry targets curl and the service comparison targets Docker Compose.

## Migration and evidence

Keep tool-specific scope and source locators with the operation when its general action and result lack detail. Preserve performance, support, timing and evidence stream. Never infer independent proficiency from guided work or promote every tool in an existing list.

- PLAN-01 has four guided procedures. Map shell capture to EX-03 capture, Nix reactivation to EX-01 recover, interpreter verification to EX-01 checkout and Git restoration to EX-03 compare. Verify the cited instructions against each operation.
- PLAN-02 has four more for Git, GitHub, GitHub Actions and the browser. Keep the distinct GitHub and GitHub Actions scopes even where they share a citation.
- PLAN-02 also records communication of evidence at week end. PLAN-05 records an unresolved response-to-event match. Retain these supplemental claims unless equivalent scheduled evidence preserves their meaning and timing. Remove the optional practice-evidence field only if no legitimate uses remain.

Compare events by item, operation and scope before and after migration. Explain intentional differences in coverage, preparation, readiness and tool reports. Keep private quiz material in the assessment checkout. TASK-192 covers the wider review of preparation across weeks.
