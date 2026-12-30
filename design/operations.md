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

| Field                                                | Staff activity · `Demonstration`        | Student activity · `LearningOperation`    | Check · `AssessmentOperation` |
| ---------------------------------------------------- | --------------------------------------- | ----------------------------------------- | ----------------------------- |
| `action`, `result`                                   | Required                                | Required                                  | Required                      |
| `requires`                                           | Required, may be empty                  | Required, may be empty                    | Required, may be empty        |
| `introduces`                                         | Required, nonempty                      | Optional, nonempty if present             | Forbidden                     |
| `practises`                                          | Forbidden                               | Required unless introducing, may be empty | Forbidden                     |
| `assesses`                                           | Forbidden                               | Forbidden                                 | Required, see quiz exception  |
| `observations`                                       | Optional, nonempty list of descriptions | Forbidden                                 | Forbidden                     |
| `role`                                               | Required, `introduce`                   | Required                                  | Forbidden                     |
| `support`, `changed-case`                            | Optional                                | Optional                                  | Forbidden                     |
| Top-level `knowledge`                                | Legacy only                             | Legacy only                               | Legacy only                   |
| `kind`, `actor`, `guidance`, `competencies`, `tools` | Forbidden                               | Forbidden                                 | Forbidden                     |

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

Write each relationship as a record.
Use direct [registry](registry.ncl) references to concepts and principles together in each knowledge list.
For exposure, put the list in `introduces.knowledge`.
For `requires`, `practises` and `assesses`, put a list under each applicable [action](model.md#what-students-should-retain) in `knowledge`.
Choose `recognize`, `recall`, `explain` or `apply` according to what students contribute.
Put exact indicator references in `levels` alongside `knowledge`.
Omit unused groups.
Exclude whole competencies, bare indicators, topics, strings, tool records and activity IDs.
Keep activity ordering and exercise dependencies on their owners.

| Relationship | What the review may count                                                                                                                   |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `requires`   | Earlier preparation needed even to follow a demonstration. Use `{}` for none. No teaching credit.                                           |
| `introduces` | Exposure through instruction or discovery. No student practice or judgment.                                                                 |
| `practises`  | A student attempt at the named performance, including a first guided attempt.                                                               |
| `assesses`   | A planned opportunity to judge the named performance under the check’s conditions. Actual attainment needs a response and a record of help. |

Compare canonical IDs after resolving aliases.
Within one operation, list each pair of item and action once across all relationships.
Different actions on the same item are independent.
List each exact level once across the operation.
Requiring Basic and practising Intermediate on the same indicator is valid.
Separate modelling and practice of the same level.
Reserve whole competencies for high-level planning, such as the source competency of a quiz question.
Never expand a competency into levels, infer a level from guidance or count a level for a related indicator.
Only explicit exact levels feed exact-level coverage.
Derive a check’s targets from the union of its solution targets.
Keep every contributing step and count the check once per target.

For student work, `introduces` alone records discovery.
Use `practises` for any performance the student attempts.
With no learning target, write `practises = {}` and omit `introduces`.
The operation keeps its place in the sequence and its prerequisites, including their tools.
It earns no introduction or practice credit.
Omitting both fields or supplying `introduces = {}` is invalid.

- **Tools.**
  Follow the [tool guide](helpers/README.md#activity-operations).
  Omit `tools` on all operations and use only exact levels for competency references.
  Keep installation conditions in the instructions and the action.
  Only exact levels in the four learning relationships can carry an interface claim.
  Each referenced level contributes every tool it declares.
  A level with `tools = []` records a reviewed performance that needs no interface.
  Keep provisioning in delivery or exercise instructions.
  Provisioning alone earns no credit.
- **Incidental solution steps.**
  Keep setup, navigation and cleanup in the parent instructions or the action of the judged step.
  Retain relevant prerequisites there.
  Split off a solution operation only when its result is independently judged.
  If nothing is judged, move the work to a student activity.
  Each solution step needs a nonempty `assesses` except for a [private quiz review gap](#quiz-sampling-and-catalogue-review).

### During migration

The compatibility reader still accepts `concepts` and `principles` lists with a separate operation-level `knowledge` annotation.
The old form allows each item in only one relationship per operation.
An unannotated prerequisite, practice or assessment keeps its action unresolved.
An introduction always records exposure, even if an old annotation names an action.

Migrate one whole operation at a time.
Remove its separate annotation and both old list names when adding relationship-specific knowledge.
Nickel resolves references to IDs and retains the new knowledge groups.
Legacy, empty and level-only relationships continue to export flat ID lists.
The [weekly intent fields](helpers/README.md#weekly-intent) use the same action groups and exact levels.

### Worked example — Recalling and applying a rule

In the [hypothetical schedule](helpers/fixtures/relationship-actions.ncl), the instructor models how a vote changes.
The demonstration introduces the composite key and the rule for replacing a vote.

```nickel
introduces.knowledge = [r.concepts.composite-key, r.principles.latest-accepted-update],
```

Students then need to remember the rule to predict and justify the new value.
The guided attempt gives them practice applying and explaining it.

```nickel
requires.knowledge.recall = [r.principles.latest-accepted-update],
practises = {
  knowledge.apply = [r.principles.latest-accepted-update],
  knowledge.explain = [r.concepts.composite-key, r.principles.latest-accepted-update],
  levels = [r.competencies.inspect-stored-state.indicators.compare-rows.levels.basic],
},
```

A separate check can ask for the prediction with `assesses.knowledge.apply`.
Only a prompt that elicits the explanation warrants `assesses.knowledge.explain`.
Neither claim gives credit for recall.

## Worked example — Week 1

In [the environment check](../labs/lab-01/lab/exercises/exercise-01/README.md), students practise running supplied shell commands during checkout.
The separate `docker-version` operation requires `run-command/basic` and practises `read-docker-version/basic` only when Docker is installed.
A shell lookup error shows where execution stopped.
Only client output can show whether a Docker server answered.
Neither observation establishes a cause or an installation requirement.

## Worked example — Week 3

In [the storage lecture](../lectures/lecture-03/session.ncl), `trace-writes` introduces `map-write/basic` on a diagram.
Students use the same rule to locate writes before predicting which records survive.
In [the restart comparison](../labs/lab-03/lab/exercises/exercise-03/README.md), students collect Docker fields with `./poll inspect` and compare the paths with the write directory.
Use `inspect-mount/basic` for collecting live readings and `map-write/basic` for interpreting the paths.
Someone given the paths can demonstrate only the latter.

Compare recorded IDs and start times with `compare-instances/basic`.
The application restart and the unavailable-storage control include direct Docker Compose commands and practise `change-container/basic`.
The database replacement helper runs Compose internally.
Running the helper alone gives no evidence of selecting a Compose command.

## Worked example — Week 7

In [the baseline exercise](../labs/lab-07/lab/exercises/exercise-01/exercise.ncl), an existing run is acceptable.
Keep `start-and-launch` as a supporting operation with `practises = {}`.
The reload checks the draft fixture and correlates the page request with a logged revision label.
Use `check-fixture/basic` and `match-response/basic` for those observations.
They leave reset, smoke-test explanation and request-to-write tracing open.

The lecture introduces `query-pgadmin/basic`.
In [the vote exercise](../labs/lab-07/lab/exercises/exercise-02/exercise.ncl), students adapt a lookup in psql before comparing anything.
Repeating it needs only the prepared query, while the comparison depends on the keys students chose.

```nickel
repeat-lookup = {
  requires = {},
  practises = {
    levels = [
      r.competencies.inspect-stored-state.indicators.query-psql.levels.basic,
      r.competencies.inspect-stored-state.indicators.compare-rows.levels.intermediate,
    ],
  },
  action = "Repeat the lookup in psql and compare the rows using the poll and voter filters you chose.",
  result = "The same key shows A before the switch and B afterwards.",
  role = "independent",
},
```

The guided check supplies saved rows and assesses only `compare-rows/basic` for that comparison.
The supporting `locate-handler` step assumes `find-handler/basic` without specifying an editor.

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
Of the 45 questions, 15 sample tool-free indicator levels, 18 assess concepts or principles and 12 need review.
Even selecting a sound explanation leaves the student’s ability to produce one open.

For each [quiz question](assessment/quiz.ncl), retain the source competency and week for eligibility, the Bloom level and the sampling metadata.
Derive assessed targets only from the solution operations.
Compare the prompt, available help and expected response with the evidence for each level.
A supplied observation can support interpretation without establishing how the student would collect it.
Record actions needed to follow the solution under `requires.knowledge`.
Record only actions the response reveals under `assesses.knowledge`.
Do not infer a knowledge action from the sampling label alone.

If no target fits, record the missing evidence in a private `review-gap` beside `assesses = {}`.
The question still counts once for scoring.
Keep the reasoning for each mapping in the instructor checkout.
Use [the preparation review](coverage.md) to identify demands that need an earlier opportunity under comparable guidance.
Review individual evidence separately before drawing conclusions about proficiency.
