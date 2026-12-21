# Software

- [SW-001 · Lecture Polls](sw/SW-001.md)
  - [SV-001 · Python vote counter](sv/SV-001.md)
  - [SV-002 · Results links and deployment](sv/SV-002.md)
  - [SV-003 · Vote storage](sv/SV-003.md)
  - [SV-004 · Staging reachability](sv/SV-004.md)
  - [SV-005 · Poll ownership](sv/SV-005.md)
  - [SV-006 · Vote change handler](sv/SV-006.md)
  - [SV-007 · Current choices and totals](sv/SV-007.md)
  - [SV-008 · Regression checks for changed votes](sv/SV-008.md)
  - [SV-009 · Results latency](sv/SV-009.md)
  - [SV-010 · Individual fault investigation](sv/SV-010.md)
  - [SV-011 · Frozen submission replay](sv/SV-011.md)
- [SW-002 · Course lab environment](sw/SW-002.md)

The [full pilot assessment](full-pilot.md) is a reference across exercises.
Before weekly numbering, SV-001 meant vote storage (now SV-003), SV-002 meant staging reachability (now SV-004) and SV-003 meant the full pilot.

## Adding software

Create `sw/SW-NNN.md` for each separately replaceable application or environment.
Assign the next unused software number and index the record here.

## Scoping a weekly variant

Each [weekly plan](../plans/README.md) owns exactly one Lecture Polls variant.
Create `sv/SV-NNN.md` with the same number as `PLAN-NNN` and index it here.
The week determines the ID. Keep it through scope changes, fixes and rebuilds.

1. Review the lecture demonstrations and lab tasks. Identify what students must see and what the implementation can hide.
2. Collect the distinct exercises linked by the lab’s activities. Only those exercises contribute [required capabilities](../capabilities/README.md). Review standalone tasks directly. A draft without exercise links still needs a scope review.
3. Choose the smallest implementation that supports the demonstrations and evidence within the cited constraints. Compare its assumptions with earlier teaching.

Review the scope whenever lecture or lab content changes. When moving an exercise, review both weeks.
Remove features that no remaining task or demonstration needs.
Weeks can share code, requirements or a tested commit. Each week can change independently.
A comparison can use several builds or fault states within one weekly scope.

Copy the structure of [SV-003](sv/SV-003.md). In the fenced TOML block, name one parent in `software`.
List the concepts, principles and operations students need beforehand in `assumes`. Use an empty array for no additional prerequisites.
Describe what is visible, hidden or excluded and why. Keep exercise assumptions and teaching targets separate.
The generated instructor guide reports earlier exposure or practice for each dependency.
Review missing mappings and exposure without practice before expecting independent work.
Neither a mapping nor earlier practice proves mastery.

## Requirements and releases

Keep the educational scope, constraints, capability tests and support judgments in this course.
In the [Lecture Polls repository](https://github.com/inno-s27-set/lecture-polls), identify each variant by its course ID and specify its complete set of functional and quality requirements.
Reference shared requirements explicitly. Nothing carries over by order or branch ancestry.
Link the applicable specification revision and tested build from the variant when available.
Follow the [lab release procedure](../delivery/lab-lifecycle.md) to track source and student revisions.

## Review a software change

For each scheduled exercise, check every required capability against the weekly variant and [lab environment](sw/SW-002.md) together.
Record shared environment controls once when the same conditions apply.
Mark support **provided** with evidence for the exact build and conditions, **missing** for a known gap or **unverified** for insufficient evidence.
Only provided capabilities count toward readiness. An omission makes no claim.
Recheck changed builds and assumptions. Never transfer a result from a different variant.
[Trace each gap to the affected outcomes and checks](../exercises/README.md#scheduling-and-review).
