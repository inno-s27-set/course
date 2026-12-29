---
id: doc-22
title: Tool proficiency as competency indicators and derived operation tool lists
created_date: '2026-12-29T21:01:13Z'
updated_date: '2026-12-29T21:01:35Z'
labels:
  - design
  - curriculum
---
TASK-290 covers the initial mapping and pilot. Start with the scheduled examples below and compare the claims each model can support.

## Proposed direction

Describe what students can do with a tool as an observable indicator of a broader engineering competency. Let authors name the interface in the indicator and refer to the performance from an operation. Derive the tools involved in learning from those references wherever the evidence permits.

A student may know how to review a diff in Git and still need help restoring one file. A single Git proficiency level would hide the difference. Likewise, students can match two supplied observations without knowing how to capture either one.

This proposal builds on doc-10 (indicator levels) and doc-19 (operation relationships). It revisits the separate tool classifications in doc-17. The current contracts in `design/operations.md` still apply. No grading changes follow from this proposal.

## What belongs in the catalogue?

- Reuse an indicator when the procedure and evidence already fit. Mention a tool as an example when another interface would demonstrate exactly the same skill.
- Add an indicator when a student could succeed at the wider task with supplied evidence yet fail to collect it, or when a distinct error calls for different practice. Name the action and the specific tool when its interface matters. Use a structured reference to the registered wiki tool for derivation.
- Apply the criteria in `design/competencies/README.md` before proposing a new competency. A new product alone gives no reason to add one.
- Keep incidental setup in instructions or environment requirements. A supplied command can still be deliberate practice if performing and explaining the procedure is the learning goal.

## Worked example — Capture an HTTP exchange with Browser DevTools

A possible indicator under `CMP:trace-behavior` is `capture-request`, with a reference to `r.tools.browser-devtools`. The key and reference syntax are illustrative. The student who receives a saved trace can practise matching events without practising capture.

| Level | Performance | Evidence |
| --- | --- | --- |
| Basic | Follow the supplied steps to capture one vote and explain how to identify its request and response. | The request path, submitted choice, response status and request ID from the same exchange. |
| Intermediate | For a changed action amid other traffic, select the relevant exchange and justify the choice. | A matching method, path and payload and a reason to exclude another request. |
| Advanced | When retries or redirects produce several exchanges, distinguish the attempts and explain what the capture leaves uncertain. | An ordered set of exchanges, identifiers and a limit on what they show about the server write. |

Entry, minimum and target are separate course judgments. Guided work alone does not establish a level or individual attainment.

## How an operation could use the indicator

Suppose students already know how to capture an exchange and use a prepared log view. They now practise explaining which request and write belong together using highlighted identifiers. A possible excerpt using the proposed capture indicator and an existing tracing indicator is

```nickel
requires = {
  levels = [r.competencies.trace-behavior.indicators.capture-request.levels.basic],
},
practises = {
  levels = [r.competencies.trace-behavior.indicators.match-events.levels.basic],
},
```

The derived list includes Browser DevTools as a prerequisite. The supplied log view contributes no log-search proficiency. If students must find the event themselves in OpenObserve, describe that separate performance and its relationship too.

| Relationship | What the tool reference would mean |
| --- | --- |
| `requires` | The procedure needs prior preparation. |
| `introduces` | Staff model the procedure or students discover it. |
| `practises` | Students apply the procedure under the recorded conditions. |
| `assesses` | The check elicits evidence of that procedure for judgment. |

Retain each relationship and level when aggregating by tool. Requiring Basic and practising Intermediate can yield one tool in an inventory and two distinct claims in a preparation review. Never expand a whole competency into all its tools or infer proficiency from guidance. Current operations accept whole competencies and exact levels, and exclude bare indicators.

## What to check against the current schedule

At course revision `d357e96`, the plan loader found 40 student operations with supporting tools. Only one had any explicit prerequisite. Of 34 student operations with targeted tools, seven assumed familiarity and four others had empty practice records. These counts describe operations, not individual tools or proof of missing learning targets. Staff demonstrations and checks also target tools.

- **Lab 1, Exercise 1, `recover`.** Students practise reactivating a Nix shell. A supplied Docker probe checks availability. Mapping every supporting tool to a prerequisite would invent a Docker requirement.
- **Lab 4, Exercise 1, `connect-and-compare-checkout`.** Guided SSH work has empty practice targets. Decide which procedure students are learning and what their result demonstrates.
- **Lab 7, Exercise 2.** Compare `capture-switch` (assumed DevTools use), `locate-handler` (assumed VS Code use and a broad code-location prerequisite), `adapt-lookup` (psql and an existing Intermediate comparison target) and `save-choices` (psql with empty practice). Check whether the evidence depends on the interface or on the query and its result.

## What a derived list can promise

Distinguish tools needed for learning from the complete inventory needed to run a lab. If either psql or pgAdmin is acceptable, listing both as required would overstate the demand. Decide how to represent alternatives, procedures with no justified level yet, incidental interfaces and incomplete records. Keep an unknown selection distinct from a reviewed empty one.

Compare the proposed results with `design/curriculum/tools.md` and its renderer in `design/helpers/render/render_tools.py`. Preserve the operation, timing, guidance, scope and source behind each claim. Keep private assessment material private. Identify what can replace `tools.supporting`, `tools.targeted` and `tools.details` before removing any fields. TASK-192 covers preparation across weeks and TASK-221 covers course expectations and assessment evidence.
