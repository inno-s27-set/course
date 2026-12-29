# Operation contracts and planned evidence

Choose the parent first.
If the instructor models a task, use a staff activity.
If students try it, use a student activity.
If someone will judge their response, use a check.
A change of actor or a move from practice to judgment needs a separate parent.

The [authoring guide](helpers/README.md#activity-operations) shows how to schedule and validate these operations.

## Field reference

Each parent lists its local operation keys once in `operations-order` and defines them in `operations`.
The loader supplies `key` and the scoped `id` and exports the ordered `operations`.
Use the resolved activity actor (lectures specify it explicitly, labs default to student).
A check always selects the assessment column, including a check whose own kind is `'Demonstration`.

| Field                                       | Staff activity · `Demonstration`        | Student activity · `LearningOperation`    | Check · `AssessmentOperation` |
| ------------------------------------------- | --------------------------------------- | ----------------------------------------- | ----------------------------- |
| `action`, `result`                          | Required                                | Required                                  | Required                      |
| `requires`                                  | Required, may be empty                  | Required, may be empty                    | Required, may be empty        |
| `introduces`                                | Required, nonempty                      | Optional, nonempty if present             | Forbidden                     |
| `practises`                                 | Forbidden                               | Required unless introducing, may be empty | Forbidden                     |
| `assesses`                                  | Forbidden                               | Forbidden                                 | Required, nonempty            |
| `observations`                              | Optional, nonempty list of descriptions | Forbidden                                 | Forbidden                     |
| `role`                                      | Required, `introduce`                   | Required                                  | Forbidden                     |
| `support`, `changed-case`                   | Optional                                | Optional                                  | Forbidden                     |
| `knowledge`, `tools`                        | Optional                                | Optional                                  | Optional                      |
| `kind`, `actor`, `guidance`, `competencies` | Forbidden                               | Forbidden                                 | Forbidden                     |

A forbidden field is invalid even when empty.
Give a nonblank action and an observable result.
Use a multiline string for either field when it contains several sentences.
Use one nonblank string per intended observation.
A presenter’s diagram can be a result.
Record what viewers should notice separately from any response they produce.

For students, use `assume` for familiar work, `introduce` for discovery, `guided` or `independent` for the conditions of practice and `practise` when help is unknown.
An operation can describe support with nonblank text and flag a changed case with a Boolean.
Lecture operations inherit support from their activity unless they specify their own.
Checks supply their own guidance, expected response and limits.
Neither help nor role supplies a missing target.

## References and coverage

Write each relationship as a record with optional lists named `concepts`, `principles`, `competencies` and `levels`.
Put direct [registry](registry.ncl) references in the matching list.
Omit unused groups.
Nickel exports a flat list of IDs in that group order, preserving order within each list.
Use concepts (`r.concepts`), principles (`r.principles`), whole competencies (`r.competencies`) and exact levels (`r.competencies.<key>.indicators.<indicator>.levels.<level>`).
Exclude bare indicators, topics, strings, tool records and activity IDs.
Keep activity ordering and exercise dependencies on their owners.

| Relationship | What the review may count                                                                                                                   |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `requires`   | Earlier preparation needed even to follow a demonstration. Use `{}` for none. No teaching credit.                                           |
| `introduces` | Exposure through instruction or discovery. No student practice or judgment.                                                                 |
| `practises`  | Student application, including a first guided attempt. Only named targets count.                                                            |
| `assesses`   | A planned opportunity to judge the named performance under the check’s conditions. Actual attainment needs a response and a record of help. |

Compare canonical IDs after resolving aliases.
List each item once across the relationships of one operation.
Requiring Basic and practising Intermediate on the same indicator is valid.
Separate modelling and practice of the same level.
A whole competency leaves proficiency open.
Never expand it into levels, infer a level from guidance or count a level for a related indicator.
Only explicit exact levels feed exact-level coverage.
Derive a check’s targets from the union of its solution targets and count the check once.

For student work, `introduces` alone records discovery.
Combine it with `practises` for application of a different item.
With no learning target, write `practises = {}` and omit `introduces`.
This preserves prerequisites, order and tools with zero introduction or practice credit.
Omitting both fields or supplying `introduces = {}` is invalid.

- **Knowledge.**
  For each concept or principle whose action matters, add one `knowledge` entry with the same `item` as its relationship and a nonempty list of distinct `actions` from `recognize`, `recall`, `explain` and `apply`.
  This annotation refines the relationship.
  It supplies no target by itself.
  Missing or empty `knowledge` leaves actions unspecified.
  Keep instructor actions out of student performance counts in the knowledge index.
  A prerequisite remains a demand even if its action is specified.
- **Tools.**
  Use [tool classifications](helpers/README.md#activity-operations) independently.
  Omit `tools` when undecided.
  Use `{ supporting = [], targeted = [] }` for no tools.
  Supply at least one of the two lists, each with direct `r.tools` records.
  List a tool once across both.
  Optional `details` may refine each listed tool once.
  Supporting use is a mention.
  For targeted tools record modelling, assumed familiarity, practice or judgment from the actor, role and check guidance.
  Tool evidence survives an empty practice record.
  It cannot satisfy a required introduction or assessment target.
  For a proposed tool-only check, identify the actual procedure to judge and review its catalogue fit before scheduling it.
- **Incidental solution steps.**
  Keep setup, navigation and cleanup in the parent instructions or the action of the judged step.
  Retain relevant prerequisites and tools there.
  Split off a solution operation only when its result is independently judged.
  If nothing is judged, move the work to a student activity.
  An empty `assesses` or a borrowed target would misdescribe the check.

## Worked example — Lecture 3

In `layers`, the instructor explains the destinations on a labelled diagram.
The earlier activity `isolate` orders the session.
In this excerpt the diagram supplies all needed context.

```nickel
trace-writes = {
  action = "Trace a write inside the mount and another outside it.",
  result = "The diagram connects only the mounted write to the volume.",
  role = "introduce",
  requires = {},
  introduces = { concepts = [r.concepts.container-writable-layer, r.concepts.named-volume] },
  observations = ["The unmounted write stays in the container’s writable layer."],
  knowledge = [
    { item = r.concepts.container-writable-layer, actions = ["explain"] },
    { item = r.concepts.named-volume, actions = ["explain"] },
  ],
},
```

In the student activity `predict-storage`, students first locate the writes.
They then use the storage rules to mark the diagram.
The marks show application.
Count explanation only if students also give reasons.

```nickel
mark-surviving-records = {
  action = "Mark surviving records after restart and after replacement with the same volume.",
  result = "Both survive restart. Only the mounted record survives replacement.",
  role = "guided",
  requires = { concepts = [r.concepts.container-writable-layer, r.concepts.named-volume] },
  practises = { principles = [r.principles.restart-preserves-writable-layer, r.principles.replacement-reuses-mounted-data] },
  knowledge = [
    { item = r.principles.restart-preserves-writable-layer, actions = ["apply"] },
    { item = r.principles.replacement-reuses-mounted-data, actions = ["apply"] },
  ],
},
```

## Worked example — Lab 7

Keep Exercise 2’s `locate-handler` in sequence.
Finding the handler enables the investigation.
The student already needs code navigation.
VS Code remains targeted with assumed familiarity.

```nickel
locate-handler = {
  action = "Locate the vote handler in source.",
  result = "The handler matches the captured request.",
  role = "assume",
  requires = { competencies = [r.competencies.locate-code] },
  practises = {},
  tools = { supporting = [], targeted = [r.tools.vs-code] },
},
```

Exercise 1 deliberately practises [running a known revision](competencies/cmp/run-known-revision.md).
Keep the two guided steps and supplied startup and reset instructions.
Use `practises = { competencies = [r.competencies.run-known-revision] }` for the startup work in `start-and-launch`.
In `reload-and-match`, students manually reload, verify both draft polls and match a request ID and logged revision to the checkout.
Record broad practice of running a known revision and [tracing behavior](competencies/cmp/trace-behavior.md).
Matching a page request to a log event leaves the request-to-write explanation in Basic `match-events` unverified.

The [exercise](../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) records the first step as follows.

```nickel
start-and-launch = {
  requires = {},
  practises = { competencies = [r.competencies.run-known-revision] },
  action = "Check the checkout, start the database, build the client and launch the server with the revision label.",
  result = "The local page loads from the labelled run.",
  role = "guided",
  tools = { supporting = [r.tools.git, r.tools.docker-compose, r.tools.uv, r.tools.pnpm], targeted = [] },
},
```

The fresh-data procedure is conditional, an existing run can be reused, and the instructions omit an explanation of what the smoke check exercises.
Neither step warrants full Basic credit.
No automated test is specified.
Keep the instructions and split unchanged for broad practice.
If Basic is intended, require the start, reset, smoke check, recorded output and explanation before claiming it.

### Worked example — A student demonstration for judgment

An instructor showing how to follow a route introduces the procedure in a staff activity.
For a separate guided demonstration check, give a worked route and ask the student to show the registration and explain which handler receives the request.
Expect the HTTP method, path and matching handler.
Opening the editor is incidental.

```nickel
identify-handler = {
  action = "Show the route registration and explain the match.",
  result = "The student matches the method and path to the registered handler.",
  requires = {},
  assesses = { levels = [r.competencies.locate-code.indicators.find-handler.levels.basic] },
},
```

This proposed prompt elicits [Basic handler identification](competencies/cmp/locate-code.md).
It leaves independent route selection open.
The original supporting step alone elicits neither explanation nor judgment.

## Quiz sampling and catalogue review

Reviewed all 45 `select` solutions in QUIZ-02 through QUIZ-10 against their prompts, expected responses and [competency descriptions](competencies/README.md).
Each quiz has five printed selections.
The sampling metadata specifies 3 recognition, 40 application and 2 explanation demands.
Keep all 45 as broad samples with no exact-level claim.
Even selecting a sound explanation leaves the student’s ability to produce one open.

For each [quiz question](assessment/quiz.ncl), retain `competency`, cognitive `level` and `sampling` (performance, scope, guidance and support).
Check that the response actually samples that competency, then explicitly name its whole registry record in `assesses`.
Keep the prompt’s limits visible.
A topic, Bloom label or selected command cannot establish execution.
Where the response directly tests a principle, name it and annotate only the action the response reveals.
Do not infer a knowledge action from the sampling label alone.

Two narrower performances merit review if instructors want separate proficiency claims.

- Predicting persistence under replacement differs from establishing a baseline, intervening and verifying [service recovery](competencies/cmp/recover-service.md).
  The storage principles already cover the prediction.
  Review an indicator only if independent storage reasoning becomes an intended engineering performance.
- Selecting a caller frame to inspect an argument differs from [following calls in source](competencies/cmp/locate-code.md).
  If live debugger navigation is intended, review a performance requiring students to select the frame and show the argument in a running program.

Neither selection establishes the wider performance.
The Lab 7 smoke-check shortfall concerns the instructions for an existing level.
Use the [competency catalogue workflow](helpers/README.md#edit-a-competency) when an intended performance and its observable evidence genuinely lack a match.
The review found no need to add a level solely to annotate these quizzes.
