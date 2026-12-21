# SET course design model

A student runs a query and shows the right row.
What can we conclude?
That depends on who chose the row, what the student predicted and how they interpreted the result.

Use this model to connect what students practise to what we can assess.
Use the [glossary](glossary.md) to look up a term.

## How the parts fit together

A topic groups material.
To find when students use it, start with the activity or outcome in a problem plan and look up the plan's position in the [schedule](weeks/schedule.toml).
A link to a guide tells readers where to look.
It says nothing about which parts students encounter.

If an activity implements an exercise, follow the exercise to its required capabilities.
Then check which software provides them.

Read the symbol beside each entity as the number allowed for one entity at the other end.
`||` means exactly one, `o|` or `|o` zero or one, `o{` or `}o` zero or more, and `|{` or `}|` one or more.
The diagram includes proposed relationships.
The tables identify which ones authors can record today.

```mermaid
erDiagram
    TOPIC }o--o{ CONCEPT : groups
    TOPIC }o--o{ PRINCIPLE : groups
    TOPIC }o--o{ OPERATION : groups
    PRINCIPLE }o--|{ CONCEPT : relates
    TOOL }o--o{ OPERATION : enables
    OPERATION }o--o{ COMPETENCY : supports
    POSITION |o--|| PLAN : schedules
    PLAN }o--o| READING : recommends
    PLAN ||--o{ ACTIVITY : contains
    PLAN ||--o{ OUTCOME : defines
    PLAN ||--o{ CHECK : specifies
    ACTIVITY }o--o| EXERCISE : implements
    EXERCISE }o--o{ CONCEPT : uses
    EXERCISE }o--o{ PRINCIPLE : uses
    EXERCISE }o--|{ OPERATION : requires
    EXERCISE }o--o{ CAPABILITY : requires
    SOFTWARE }o--o{ CAPABILITY : provides
    EXERCISE }o--o{ CONSTRAINT : cites
    SOFTWARE }o--o{ CONSTRAINT : cites
    ACTIVITY }|--|{ OUTCOME : addresses
    ACTIVITY }o--o{ CONCEPT : uses
    ACTIVITY }o--o{ PRINCIPLE : uses
    ACTIVITY }o--o{ OPERATION : uses
    OUTCOME }o--o{ CONCEPT : requires
    OUTCOME }o--o{ PRINCIPLE : requires
    OUTCOME }o--o{ OPERATION : requires
    OUTCOME }o--o{ COMPETENCY : targets
    OUTCOME ||--|| CRITERION : states
    CHECK }|--|{ OUTCOME : samples
    CHECK ||--o{ EVIDENCE : elicits
    CRITERION }o--o{ EVIDENCE : evaluates
    EVIDENCE }o--o{ COMPETENCY : informs
```

## Who maintains each link?

Find a link by the entity it starts from, then use the **Source** column to see where to maintain it.

Derive the reverse lookup in the last column from that source, even when an index or example repeats the link.

- **Existing** describes current records, including draft plans and proposed catalogue entries.
- **Proposed** describes a link the current format does not capture explicitly.
- **Judgment** requires a person to interpret evidence.

| Link | Meaning | Source | Derived inverse |
| --- | --- | --- | --- |
| Activity addresses outcome | Students work towards this performance. | Existing `activities[].outcomes` | Activities for an outcome |
| Activity implements exercise | An activity names at most one exercise. An exercise can await scheduling or span several activities. | Optional `activities[].exercise` in the plan | Activities for an exercise |
| Activity uses concept, principle or operation | Students encounter or use this item in a specific role. | [Granular links](helpers/README.md#granular-teaching-links) in `activities[].teaching` or legacy OP IDs in `activities[].operations` | Activities using an item, by role |
| Check elicits evidence | A student may produce observations or explanations. | Existing `checks[].evidence` describes what to seek. Actual evidence comes from the demonstration or submission. | Check that prompted an observation |
| Check samples outcome | The check probes a particular part of the performance. | `checks[].outcomes`, `evidence` and `limit`, with optional `items` and `guidance` | Checks for an outcome |
| Criterion evaluates evidence | Decide which part of the standard the observation meets. | Judgment against the outcome criterion and limit | Evidence considered for a criterion |
| Evidence informs competency | Decide what the student demonstrated with the help received. | Judgment using the CMP's expectations and the observed work | Evidence supporting a competency judgment |
| Exercise or software cites constraint | Cite any applicable limits and explain their effect. Each limit can apply to many exercises and software choices. | Pilot links from each exercise or software record to [course constraints](constraints.md) | Exercises and software to review when a limit changes |
| Exercise requires capability | Specify any behavior, control or observation needed to complete the task. | Pilot capability references on the exercise | Exercises affected by a gap |
| Exercise requires operation | Identify at least one action students must perform, including any assumed skills. | Pilot OP links with roles on the exercise | Exercises requiring an operation, by role |
| Exercise uses concept or principle | Identify any distinctions or rules students assume or practise. | Pilot item links with roles on the exercise | Exercises using an item, by role |
| Operation supports competency | The action can contribute to a decision. | Proposed CMP references on the OP record. Today its **Independent decision** gives an example. | Operations that can support a competency |
| Outcome requires concept, principle or operation | The performance depends on this item. | Optional `outcomes[].items`. Existing `outcomes[].requires` names earlier outcomes only. | Outcomes depending on an item |
| Outcome states criterion | The standard for this performance. | Existing `outcomes[].criterion` | Outcome owning the criterion |
| Outcome targets competency | The performance contributes to a broader ability. | Existing `outcomes[].targets` and `rationale` | Outcomes targeting a CMP |
| Plan contains activities, defines outcomes and specifies checks | Each detailed record belongs to one problem. | Existing `plan.toml` lists `activities`, `outcomes`, `checks` | Owning plan for each record |
| Plan recommends reading | A page supplies background. | Existing `notes` path, required with a summary `check` | Plans pointing to a page |
| Position schedules plan | The entry's position gives the teaching week. | Existing `schedule.toml` order of directory IDs. The plan's `week` is its stable problem key. | Current position of a plan |
| Principle relates concepts | The rule depends on these distinctions. | Existing concept links in the principle statement | Principles using a concept |
| Software provides capability | Several applications or environments may provide the same capability. A requirement can have no known provider. | Pilot capability references with supporting evidence on each software record | Candidate providers for a capability |
| Tool enables operation | Students can perform the action with this tool. | Existing OP **Tools** list | Operations available with a tool |
| Topic groups concept, principle or operation | The guide develops this distinction, prediction or action. An item may belong to several topics or none. | Optional [Members list](topics/containers.md#members) in the guide, by record ID | Topics for an item |

### Catalogue

When recording explicit topic membership, maintain it only in the guide’s [Members list](topics/containers.md#members).
Keep the existing OP **Topic** field as a navigation link during migration.
For example, [OP-011](operations/op/OP-011.md) points to lab setup in delivery guidance.
Do not turn that link into a topic or treat it as an exhaustive membership list.
Treat catalogue backlinks, index entries and incidental mentions as pointers.

### Plans and assessment

A plan may be unscheduled.
Each occupied position selects one plan, at most once in the schedule.
A summary plan can omit all three detailed lists.
In the [Week 7 pilot](weeks/WEEK-07/plan.toml), every detailed outcome has at least one activity and one check, and each activity and check names at least one outcome in that plan.

### Exercises and software

An [exercise](glossary.md#exercise) describes what students set out to accomplish.
An [activity](glossary.md#activity) schedules part or all of that work.
Splitting diagnosis and repair across two activities changes the timetable while preserving the exercise.
A demonstration can stand alone.

The [exercise catalogue](exercises/README.md) shows how persistence and staging exercises link to teaching items and required capabilities.

Use **assume** for prerequisite concepts, principles and operations and **practise** for those students develop in the exercise.
Keep the minutes, support and planned teaching roles for each step in the plan.
Derive scheduled coverage from those activities alone.
To find an exercise’s outcomes in a plan, follow its activities to the outcomes they address.
To find the exercises contributing to an outcome, follow the same links in reverse.
An unscheduled exercise has no plan-specific outcome yet.

A tool enables a student to perform an operation. Its presence alone cannot establish that the target system exposes the necessary state.
For each required capability, look for evidence that the chosen application and lab environment together provide it under the cited constraints.
Treat unverified support as an open question.
If a capability is missing, follow the affected activities to their outcomes before changing the exercise or selecting different software.
In reverse, collect the capabilities required by the planned exercises to define what a replacement application must supply after accounting for what the environment already provides.

#### Week 3 persistence

[Lecture Polls](software/sw/SW-001.md) lacks a runnable save and lookup for [CAP-001](capabilities/cap/CAP-001.md).
Until students can retrieve the same vote, neither a disappearance nor a successful repair can be demonstrated.
Supply a working build with a lookup by poll and voter, or select another application that exposes an identifiable record.

The [lab environment](software/sw/SW-002.md) still needs a test of [CAP-003](capabilities/cap/CAP-003.md).
Suppose students can restart the database but cannot replace its container.
Follow [EX-001](exercises/ex/EX-001.md) to the [instructor guide](weeks/WEEK-03/README.md#instructor-guide).
In `compare`, even a broken mount passes the restart test.
In `repair`, students cannot show that the corrected mount preserves a fresh record across replacement.
Both activities address W3-02.

To preserve W3-02, provide controlled replacement or move the exercise to an environment that supports it.
Otherwise revise the outcome and the [mount-demo check](weeks/WEEK-03/README.md#assessment-coverage) to reflect what students can demonstrate.

## Reading teaching coverage

Record the role for each item separately.
A student can practise one action while assuming another in the same activity.

- **Introduce** when the instructor explains or models the item.
  This establishes planned exposure.
- **Practise** when students use the item themselves.
  Describe which choices the instructions supply.
- **Assume** when the task relies on prior learning without teaching or rehearsing it.
  Count this as a prerequisite only.
- **Check** when a prompt asks students to demonstrate a particular part of an outcome.
  Follow the check to its outcome and count only items the requested evidence can establish.

For practice and checks, distinguish [guided practice](glossary.md#guided-practice) from [independent work](glossary.md#independent-work).
Use the activity's `support` and the check's limits to describe planned help.
Record actual hints when judging a demonstration.
Leave unspecified guidance unknown.
Bloom level, grades and the presence of a check cannot establish independence.

Group explicit item links by topic and scheduled position.
Keep the item, role and source visible.
Neither membership nor `notes` contributes coverage on its own.
Missing links in a partially mapped plan leave coverage unknown.

### One topic across weeks, several topics in one activity

These interpretations illustrate the roles using draft plans. Weeks 3 and 4 record them explicitly.

- In [Week 3](weeks/WEEK-03/plan.toml), introduce the writable layer and named volume.
  Students practise [inspecting mounts](operations/op/OP-015.md) and compare their prediction with what survives replacement.
  The summary check asks them to explain survival with a changed mount using [PRIN-002](principles/prin/PRIN-002.md).
  The Containers reading gives no evidence of practice with build caching.
- In [Week 4](weeks/WEEK-04/plan.toml), students investigate a service reachable only from the VM.
  They inspect the [published port](concepts/concept/CONCEPT-005.md), which belongs to both Containers and Networking, and trace the proxy route.
  The Networking reading alone would hide that overlap.
  The task gives no reason to count storage again.
- In [Week 7](weeks/WEEK-07/plan.toml), the ten-minute `trace` activity links Browser (OP-006), Observability (OP-004) and Backend (OP-007) to W7-02.
  Students practise all three operations with guidance, reusing the Week 5 search and a supplied log message to locate the missing filter.
  Count ten minutes once.
  A passing API check cannot establish that the student found the code independently.

## What students practise

In the [Containers example](topics/containers.md#worked-example), students distinguish a named volume from a container’s writable layer.
These are [concepts](glossary.md#concept).
Students apply a [principle](glossary.md#principle) about the lifetime of each kind of storage to predict which files survive replacement.
They inspect the running container to check the assumptions behind their prediction.

Several [topics](glossary.md#topic) can give the same [operation](glossary.md#operation) different contexts.
A [tool](glossary.md#tool) gives the student a way to perform it.
For example, the database guide covers reading stored data, and several SQL clients can run the same query.

One operation can contribute to several [competencies](glossary.md#competency).
Reading a row helps a student [inspect stored state](competencies/cmp/CMP-012.md).
Matching it to a request also helps them [trace system behavior](competencies/cmp/CMP-002.md).
Competencies can draw on other competencies.
For example, [diagnosing a discrepancy](competencies/cmp/CMP-003.md#dependencies) draws on reproduction and tracing.

## How teaching and assessment connect

The [weekly plan](curriculum/scope.md) organizes time around [problems](glossary.md#problem).
A problem keeps its identity if it moves to another week.
The [Week 7 pilot](weeks/WEEK-07/plan.toml) shows how to break a problem down into [learning outcomes](glossary.md#learning-outcome).
Each outcome states an action, a [criterion](glossary.md#criterion) and a limit on what is expected.

An [activity](glossary.md#activity) can give students practice.
A [check](glossary.md#check) gives someone a chance to observe what they achieved.
Both can address several outcomes.
For example, the pilot's `api-count` check covers W7-03 and W7-04.
Its result provides [evidence](glossary.md#evidence) about the counts returned by the API.
It leaves open whether the student used a debugger or inspected a new row.

To judge a competency, compare the evidence with the expected performance and account for any help the student received.
Whether every student must demonstrate that competency is a [separate assessment decision](competencies/README.md#what-the-exam-can-establish).

## Worked example

Ana switches her vote from A to B, but the screen still shows A.
Did the application store her new choice?

1. **Guided practice.**
   Give students a query for Ben's vote and ask them to show the row in [psql](tools/tool/TOOL-001.md).
   Running the same query in a graphical SQL client changes the tool.
   The operation remains [execute a read-only SQL query](operations/op/OP-001.md).
2. **Changed case.**
   Give students Ana's report and the working query for Ben.
   Ask them to predict what they would see if the write failed and if only the display was stale.
   Let them choose the filters and observations.
3. **Evidence of independent judgment.**
   A student selects Ana and the affected poll, shows A before the switch and B after it, and explains why a lost write is unlikely.
   The row alone cannot tell them where the display went wrong.
   That explanation and the two observations support [CMP-012](competencies/cmp/CMP-012.md).
   If a tutor supplied the filters, the same rows leave the student's ability to select the relevant case untested.

## Where to record a change

| What changed?                                                         | Where to record it                                                                                                    |
| --------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| A term needs clarification, such as an abbreviation or a kind of help | Add a [glossary entry](glossary.md) alone. Extend this model when the relationships change.                           |
| A subject needs its own scope and worked example                                        | Add a [topic guide](topics/README.md).                                                                                |
| Students use another client for the same action                       | Follow the [tool rules](tools/README.md#adding-a-record) and link it to the existing operation.                       |
| Students perform a new reusable action with an observable result      | Follow the [operation rules](operations/README.md#adding-a-record). Keep one-off instructions in the exercise.        |
| Students make a distinct decision independently                       | Apply the [competency inclusion rules](competencies/README.md#when-to-add-a-competency) before creating a CMP record. |
