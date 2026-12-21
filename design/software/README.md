# Software

- [SW-001 · Lecture Polls](sw/SW-001.md)
  - [SV-001 · Vote storage](sv/SV-001.md)
  - [SV-002 · Staging reachability](sv/SV-002.md)
  - [SV-003 · Full pilot](sv/SV-003.md)
- [SW-002 · Course lab environment](sw/SW-002.md)

## Adding software

Create `sw/SW-NNN.md` for each separately replaceable application or environment.
Create `sv/SV-NNN.md` for each independently scoped implementation.
Assign the next unused number in each series, index it here and keep IDs through renames.
Never reuse retired IDs. Rebuilding the same scope keeps its variant ID.

## Choosing a variant

Start with the [exercise](../exercises/README.md) and its required [capabilities](../capabilities/README.md).
Choose the smallest scope that lets students collect the evidence within the cited constraints.
A lab can reuse a variant, omit earlier features or compare implementations.
List the IDs in the activity’s optional `variants` array.

Copy the structure of [SV-001](sv/SV-001.md). In the fenced TOML block, name one parent in `software`.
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

For each scheduled exercise, check every required capability against the selected variants and [lab environment](sw/SW-002.md) together.
Record shared environment controls once when the same conditions apply.
Mark support **provided** with evidence for the exact build and conditions, **missing** for a known gap or **unverified** for insufficient evidence.
Only provided capabilities count toward readiness. An omission makes no claim.
Recheck changed builds and assumptions. Never transfer a result from a different variant.
[Trace each gap to the affected outcomes and checks](../exercises/README.md#scheduling-and-review).
