# Exercises

Can students [diagnose a lost submission](ex/EX-001.md) with [Lecture Polls](../software/sw/SW-001.md) on the [course lab environment](../software/sw/SW-002.md)?
The application still needs a working save and lookup. The environment needs a rehearsal with that build.
Read the [capabilities](../capabilities/README.md) as tests for any candidate combination.

## Adding records

Assign the next unused number for exercises. Keep IDs through renames and scheduling changes and never recycle retired numbers.
Link new exercises here.

Create `ex/EX-NNN.md` for a student task with a distinct goal and observable result.
Link at least one operation and any relevant concepts and principles under **Assume** or **Practise**.
Link required capabilities and explain how applicable [constraints](../constraints.md) affect the task.

## Scheduling and review

In a [weekly plan](../weeks/WEEK-03/plan.toml), set `exercise = "EX-001"` on each relevant activity.
Omit the field for standalone activities. Keep outcomes, timing, support and teaching roles in the plan.
An exercise can await scheduling. Its item lists never add teaching coverage.

To review a gap, find the capability ID in `ex/`, then the exercise ID in the plans.
Follow each matching activity's `outcomes` in the same plan and review the corresponding checks.
See the [Week 3 replacement example](../model.md#week-3-persistence).
