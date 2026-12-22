# Software variants

[Lecture Polls](../course-decisions/cdr/CDR-002.md#teaching-project) is the course application.
These records are historical. Use the [plan and instructor brief](../plans/README.md) for each week and edit [exercise requirements](../exercises/README.md) at their source.

- [SV-001 · Python vote counter](sv/SV-001.md) · [Current brief](../plans/plan/PLAN-001/brief.md)
- [SV-002 · Results links and deployment](sv/SV-002.md) · [Current brief](../plans/plan/PLAN-002/brief.md)
- [SV-003 · Vote storage](sv/SV-003.md) · [Current brief](../plans/plan/PLAN-003/brief.md)
- [SV-004 · Staging reachability](sv/SV-004.md) · [Current brief](../plans/plan/PLAN-004/brief.md)
- [SV-005 · Poll ownership](sv/SV-005.md) · [Current brief](../plans/plan/PLAN-005/brief.md)
- [SV-006 · Vote change handler](sv/SV-006.md) · [Current brief](../plans/plan/PLAN-006/brief.md)
- [SV-007 · Current choices and totals](sv/SV-007.md) · [Superseded by the Week 7 pilot](../exercises/week-7.md)
- [SV-008 · Regression checks for changed votes](sv/SV-008.md) · [Current brief](../plans/plan/PLAN-008/brief.md)
- [SV-009 · Results latency](sv/SV-009.md) · [Current brief](../plans/plan/PLAN-009/brief.md)
- [SV-010 · Individual fault investigation](sv/SV-010.md) · [Current brief](../plans/plan/PLAN-010/brief.md)
- [SV-011 · Frozen submission replay](sv/SV-011.md) · [Current brief](../plans/plan/PLAN-011/brief.md)

The [full pilot assessment](full-pilot.md) is a reference across exercises.
Before weekly numbering, SV-001 meant vote storage (now SV-003), SV-002 meant staging reachability (now SV-004) and SV-003 meant the full pilot.

## Shared lab environment

The [VM specification](https://github.com/inno-s27-set/lab-vms/blob/5625ab5c65f34e9d0905712f6022f04cbeb81a8a/README.md) supplies rootless Docker and Compose.
The [guest check](https://github.com/inno-s27-set/lab-vms/blob/5625ab5c65f34e9d0905712f6022f04cbeb81a8a/tests/guest-smoke.sh#L59) checks the Compose version.
The [QEMU test](https://github.com/inno-s27-set/lab-vms/blob/5625ab5c65f34e9d0905712f6022f04cbeb81a8a/tests/qemu-smoke.py#L467) brings a different stack down and back up.
See the [lab lifecycle](../delivery/lab-lifecycle.md#environment-responsibilities) for laptop, CI and staging responsibilities.
Verify exercise-specific behavior on the exact release and platform used by students.

## Scoping a weekly variant

Each [weekly plan](../plans/README.md) owns exactly one Lecture Polls variant.
Create `sv/SV-NNN.md` with the same number as `PLAN-NNN` and index it here.
The week determines the ID. Keep it through scope changes, fixes and rebuilds.

1. Review the lecture demonstrations and lab tasks. Identify what students need to observe and which implementation details they can leave to supplied tools.
2. Collect the distinct exercises linked by the lab’s activities. Only those exercises contribute [required capabilities](../capabilities/README.md). Review standalone tasks directly. A draft without exercise links still needs a scope review.
3. Choose the smallest implementation that supports the demonstrations and evidence within the cited constraints. Compare its assumptions with earlier teaching.

Review the scope whenever lecture or lab content changes. When moving an exercise, review both weeks.
Remove features that no remaining task or demonstration needs.
Weeks can share code, requirements or a tested commit. Each week can change independently.
A comparison can use several builds or fault states within one weekly scope.

Copy the structure of [SV-003](sv/SV-003.md).
Start the file with YAML frontmatter above the title.

- `status` records scope maturity (`draft`, `proposed` or `accepted`).
- `assumes` lists the concepts, principles and operations students need beforehand for this variant.
- `constraints` lists the constraint IDs cited in the scope and environment checks.
- `implementation.status` records whether a runnable build exists. Use `unverified` when unknown, `unavailable` when none exists and `available` when one exists. Assess capability support separately.

Use `[]` for an empty list.

Describe what students inspect, what supplied tools handle and what the exercise excludes. Keep exercise assumptions and teaching targets separate.
The generated instructor guide reports earlier exposure or practice for each dependency.
Review missing mappings and exposure without practice before expecting independent work.
Neither a mapping nor earlier practice proves mastery.

## Acceptance scenarios

Use [SV-007](sv/SV-007.md) as a detailed template. Each variant owns local IDs for its
`fixtures`, `faults`, `states`, `observations` and `transitions`. A state lists active faults.
Each transition names a fixture, environment, action, resulting state (`to`) and expected
observations (`observe`). Omit `from` for independent setup. Otherwise the previous
scenario must leave the session in the required state. Specify the starting revision, configuration, seed and checks for restoring each comparison without overwriting student edits.
Describe details outside the teaching scope once for the variant. Map capabilities to expected observations in `capability_observations`.
These are requirements. Record test evidence separately against a pinned build.

Each lecture activity, lab activity and check in a detailed plan names the required
transitions in `software` or explains why none are needed in `no_software`.
Consecutive activities can share a transition without rerunning it.
Checks can reference saved evidence from several scenarios without changing the running state.

## Instructor briefs

The [generator](../helpers/render_briefs.py) uses the opening scope text before the first
second-level heading. Record `application`, `environment`, `hidden`, `reset` and `open_questions`
as text in the variant frontmatter. Link the product specification and tested build when available
using HTTPS URLs in `implementation.specification` and `implementation.revision`.
Use `hidden` for details students need not operate or explain. Make the working source, fault changes and all repair candidates available together, even for supervised investigations and replay.
Keep staff judgments, marking notes and private development history separate. A prediction needs a reason even when the diff is familiar.

Only lab activities with an `exercise` contribute exercise capabilities.
Use explicit links under “Required capabilities” in each exercise.
The brief lists shared capabilities once, links all contributing activities and shows
the acceptance scenarios for demonstrations, standalone tasks and checks separately.
Review unresolved gaps and measured support before delivery.
Follow the [regeneration and drift checks](../AGENTS.md#validate-from-the-repository-root).

## Requirements and releases

Keep the educational scope, constraints, capability tests and support judgments in this course.
Prepare the implementation in [independent private repositories](../course-decisions/cdr/CDR-009.md).
Specify the exact application, environment, dependencies and checks in each lab repository.
Reference shared requirements explicitly. Nothing carries over by order or branch ancestry.
Link the applicable specification revision and tested build from the variant when available.
Follow the [lab release procedure](../delivery/lab-lifecycle.md) to track source and student revisions.

## Review a variant change

For each scheduled exercise, check every required capability against the application and environment together in the weekly variant.
Keep rehearsal instructions for unscheduled exercises in the full pilot assessment.
Mark support **provided** with evidence for the exact build and conditions, **missing** for a known gap or **unverified** for insufficient evidence.
Only provided capabilities count toward readiness. An omission makes no claim.
Recheck changed builds and assumptions. Never transfer a result from a different variant.
[Trace each gap to the affected outcomes and checks](../exercises/README.md#scheduling-and-review).
