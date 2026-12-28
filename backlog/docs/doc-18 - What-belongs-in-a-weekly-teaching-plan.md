---
id: doc-18
title: What belongs in a weekly teaching plan
created_date: '2026-12-27T23:27:15Z'
labels:
  - curriculum
  - nickel
---
## What the plan owns

A week brings together assumptions, intended outcomes, sequencing and scheduled activities. The instructor overview can assemble material from several sources. Giving every section of that overview a field in the plan makes authors maintain the same information in multiple places.

Keep `inputs.assumed` and `outcomes.expected` independently authored as described in doc-15. Keep `requires` for explicit dependencies between weeks, including the empty list in PLAN-01. A scheduling decision can stand even when students already know the material. Keep the lecture and lab or defense references described in doc-13.

Retain `key` for existing references, including the central Software Project mapping in `design/curriculum/swp-evidence.ncl` (TASK-268). Leave `status` and unrelated fields such as quiz links and other evidence unchanged.

## Where each field goes

| Current plan field | Authoring rule |
| --- | --- |
| `title` | Identify plans by week and PLAN-NN. A lecture may have its own title. The defense week needs no lecture or substitute plan title. |
| `notes` | Link useful guidance from the activity that uses it. |
| `swp` | Remove the display label. Keep the central evidence and citations. |
| `level` | Remove the single Bloom label. Use the actions attached to individual knowledge outcomes. |
| `limit` | Fold meaningful boundaries into `outcomes.expected.scope`. |
| `question` | Put the motivating question in the lecture. |
| `materials` | Specify supplies with the lecture or lab that needs them. |
| `background` | Keep assumptions in `inputs.assumed.background`. Move any teaching advice to the relevant activity. |
| `instructions` | Keep timing with the scheduled activity and preserve unique delivery constraints and references. |
| `help` | Put interventions and fallback options in lab instructor guidance. |
| `support-notes` | Record staffing, setup risks and rehearsal observations in delivery documentation. |
| `assessment-notes` | Keep grading rules and evidence limitations with the relevant assessment or check. |
| `staff-tools` | Declare staff requirements with the activities that need them. Aggregate them separately from student tool outcomes and practice. |

## Week 1 example

Keep prior programming as an assumption. Put modelling Bash lookup and dictionary assignment with the teaching activities. Include the exclusions for Nix authoring and independent Git recovery in the expected scope.

Use the scheduled checkout and recovery durations once. Preserve the shared Lab 0 allowance and its decision link, the option to trace on paper while blocked, the local retry requirement and the distinction between guided practice and graded evidence. Staff still need to see GitHub and Docker requirements even though neither is a Week 1 student tool target.

## What readers should see

The weekly overview and brief should still lead instructors to the guidance they need. Reviewers should be able to compare intended outcomes with actual practice and checks, inspect week dependencies and distinguish unknown staff requirements from an explicitly empty list. Check the generated index, coverage, readiness, tool and revision reports for missing information and broken links.
