---
id: doc-15
title: Weekly inputs and expected outcomes in teaching plans
created_date: '2026-12-27T20:49:04Z'
labels:
  - curriculum
---
## What does a week assume and what should it deliver?

In each weekly `plan.ncl`, author the assumptions instructors accept and the outcomes they intend. Derive what the scheduled materials require, teach, practise and check. If an exercise disappears, its expected outcome must remain visible. If a quiz gets harder, the extra demand must appear without changing the target.

This revises the treatment of weekly intent and review judgments in doc-12 and doc-13. Keep course expectations in the curriculum and operation mappings with their owners as described in doc-14. Weekly choices can differ from course exit targets. They need no separate outcome IDs or links from checks.

## What authors write

This illustrative fragment uses the same direct registry references as exercise operations. It does not settle the targets for Week 3.

```nickel
inputs = {
  assumed = {
    tools = [r.tools.terminal-and-shell],
  },
},
outcomes = {
  expected = {
    knowledge = [
      { item = r.principles.replacement-reuses-mounted-data, actions = ["explain"] },
    ],
    competencies = [
      r.competencies.inspect-stored-state.indicators.compare-rows.levels.basic,
    ],
  },
},
```

Both groups support knowledge actions, tools and competency indicator levels. Resolve IDs on export. Preserve relevant scope and limits, such as experience running a supplied command. Leave undecided expectations visibly open. Copying every scheduled activity into the expected list would hide the very gaps this comparison should reveal.

## What the weekly view derives

| Question | Evidence |
| --- | --- |
| What must students bring? | Trace requirements from operations, checks and prerequisites to their first use. Separate demands met earlier in this week from those that rely on prior preparation. |
| What did earlier weeks cover? | List earlier introductions, practice and checks separately for each input. Derive checked inputs from earlier assessment operations. No author maintains an inputs.checked list. |
| What does the week deliver? | Show introductions, practice and checks by source, including lecture, lab and scheduled quiz. Compare each action with the expected outcomes in both directions. |

Match the specific knowledge action or indicator level and preserve decision scope, tool use, guidance and source order. An assumption records what staff accept without verification. It cannot create a check. A check records an opportunity to assess, and individual attainment requires student responses. Keep planned and authored evidence distinguishable.

For example, suppose the lecture explains volume reuse and a lab asks students to predict which votes survive replacement. If the mapped action is apply, show the additional application practice and the absence of mapped explanation practice. If next week opens with a quiz asking students to explain reuse, that check belongs to next week. It cannot supply preparation for itself. A guided explanation would still leave independent performance unresolved.

Flag demands with no matching preparation or accepted assumption. Distinguish a missing mapping from a confirmed gap. Where order, guidance or source coverage is incomplete, show what remains unknown. A target without a check invites review. It does not impose a new assessment rule.

## Retiring weekly coverage files

Remove the eleven adjacent `design/plans/plan/PLAN-*/coverage.ncl` files and imports. Preserve supported assumptions in the plans, including their qualifications. Keep actionable unresolved findings in Backlog and retain genuine observations with their evidence. Do not introduce another weekly review file or infer complete coverage from silence. Preserve the instructor coverage report, student revision guide and their privacy boundary. Lecture-specific helpers with the same filename are outside this change.

TASK-192 covers investigation of specific assessment paths. Its evidence and limits can be recorded with the review findings without maintaining a second weekly inventory.
