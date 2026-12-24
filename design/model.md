# SET course design model

> **Example.**
> A student runs a query and shows the right row.
> What can we conclude?
> That depends on who chose the row, what the student predicted and how they interpreted the result.

Use this model to connect what students practise to what we can assess.
Use the [glossary](glossary.md) to look up a term.

## What students practise

Students distinguish [concepts](glossary.md#concept) and use [principles](glossary.md#principle) to make predictions.

> **Example.**
> In the [Containers guide](plans/containers.md#worked-example), students distinguish a named volume from a container’s writable layer.
> Students use the lifetime of each kind of storage to predict which files survive container replacement.
> They inspect the running container to check the assumptions behind their prediction.

An [activity](glossary.md#activity) organizes a stage of work.
Its [operations](helpers/README.md#activity-operations) describe one expected path through that work.
The activity supplies the situation, actor, support and outcomes.
Each operation describes an action, its expected result and any [tools](glossary.md#tool) used.
Students can take another path.
A successful result alone cannot establish which path they took.

For each operation, distinguish what students already need from what instruction introduces and what they practise.
All three roles can apply to concepts, principles and [competencies](glossary.md#competency).
Read the actions in order.
An earlier introduction or practice can provide planned preparation for a later action.
A requirement that precedes all such preparation remains a prerequisite on entry.
An explicit exercise entry requirement always applies before the first activity.
Teaching coverage leaves individual readiness open.

Competencies can draw on other competencies.

> **Example.**
> [Diagnosing a discrepancy](competencies/cmp/CMP-003.md#dependencies) draws on reproduction and tracing.

## How teaching and assessment connect

The [weekly plan](curriculum/scope.md) organizes time around [problems](glossary.md#problem).

> **Example — Lecture Polls.**
> [A changed vote leaves the tally unchanged](../lectures/lecture-07/session.ncl).
> The [browser comparison](plans/browser.md#proposal--compare-the-vote-exchange-with-the-results-page) asks whether the page agrees with the server.
> The [stored vote investigation](plans/plan/PLAN-07/brief.md#lab-07ex-02) asks what the stored choices imply.
> Either question could also help investigate a different problem.

Describe the [problem](helpers/README.md#define-a-problem) where students encounter it.
Each activity can ask a different question about the same observations.
The plan schedules the exercises students will work on.

A plan breaks a problem down into [learning outcomes](glossary.md#learning-outcome).
Each outcome states an action, a [criterion](glossary.md#criterion) and a limit on what is expected.
Each plan owns its [outcome definitions](helpers/README.md#detailed-lab-plans).
An outcome can depend on earlier outcomes in the plan and name the concepts, principles and competencies students need.
Lecture activities, lab activities and checks use [registry bindings](helpers/README.md#shared-nickel-registry).
The loader checks the owning plan before resolving a local ID (`OUT-NN`).
References outside the plan include the plan ID (`PLAN-NN/OUT-NN`).

An [activity](glossary.md#activity) can give students practice.
A [check](glossary.md#check) gives someone a chance to observe what they achieved.
Both can address several outcomes.
The activity describes the expected [evidence](glossary.md#evidence).
The plan specifies what a check samples.

> **Example — Lecture Polls, week 7 pilot.**
> Each voter contributes only their latest choice in a poll.
> The [pilot’s `api-count` check](plans/plan/PLAN-07/plan.ncl) samples the result associated with [`PLAN-07/OUT-03`](plans/plan/PLAN-07/outcomes.ncl).
> Students explain the erroneous allocation in a local replay.
> The deployed API check is a separate grading requirement.
> Running the check shows which counts the API actually returns.
> The result leaves open whether the student used a debugger or inspected a stored choice.

To judge a competency, compare the evidence with the expected performance and account for any help the student received.
Whether every student must demonstrate that competency is a [separate assessment decision](competencies/README.md#what-the-exam-can-establish).

## Worked example

In Lecture Polls, Ana switches her vote from A to B, but the screen still shows A.
Did the application store her new choice?

1. **Guided practice.**
   Give students a query for Ben's vote and ask them to show the row in [psql](../wiki/database.md#psql).
   Running the same query in a graphical SQL client changes the tool.
   The supplied filters let students retrieve the row without choosing the key.
2. **Changed case.**
   Give students Ana's report and the working query for Ben.
   Ask them to predict what they would see if the write failed and if only the display was stale.
   Let them choose the filters and observations.
3. **Evidence of independent judgment.**
   A student selects Ana and the affected poll, shows A before the switch and B after it, and explains why a lost write is unlikely.
   The row alone cannot tell them where the display went wrong.
   That explanation and the two observations support [CMP-012](competencies/cmp/CMP-012.md).
   If a tutor supplied the filters, the same rows leave the student's ability to select the relevant case untested.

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

Group explicit item links by topic and week.
Keep the item, role and source visible.
Membership, `notes` and wiki `readings` provide context only.
Missing links in a partially mapped plan leave coverage unknown.

An activity can draw on several topics at once.
Count its duration once because the same minutes cover all those topics.
A passing check alone cannot establish which steps students performed independently.
See [how to trace coverage across plans](helpers/README.md#trace-coverage-across-plans).
Compare [exercise prerequisites](curriculum/prerequisites.md) with earlier teaching and [trace a handler lookup](helpers/README.md#trace-exercise-prerequisites) from the lab schedule.

## How the parts fit together

A topic groups material.
To find when students use it, start with the activity or outcome in a weekly plan and read the week number from its [plan ID](plans/README.md).
A link to a guide tells readers where to look.
It says nothing about which parts students encounter.

For a scheduled exercise, compare its required capabilities with what students can observe in the pinned lab and its environment.
Each activity belongs to either the exercise or the plan.
The outcome links below apply to scheduled activities.

Read the symbol beside each entity as the number allowed for one entity at the other end.
`||` means exactly one, `o|` or `|o` zero or one, `o{` or `}o` zero or more, and `|{` or `}|` one or more.
The diagram includes recorded links, proposed relationships and judgments.

```mermaid
erDiagram
    TOPIC }o--o{ CONCEPT : groups
    TOPIC }o--o{ PRINCIPLE : groups
    PRINCIPLE }o--|{ CONCEPT : relates
    TOOL }o--o{ OPERATION : enables
    OPERATION }o--o{ CONCEPT : requires
    OPERATION }o--o{ CONCEPT : introduces
    OPERATION }o--o{ CONCEPT : practises
    OPERATION }o--o{ PRINCIPLE : requires
    OPERATION }o--o{ PRINCIPLE : introduces
    OPERATION }o--o{ PRINCIPLE : practises
    OPERATION }o--o{ COMPETENCY : requires
    OPERATION }o--o{ COMPETENCY : introduces
    OPERATION }o--o{ COMPETENCY : practises
    ACTIVITY }o--o| PROBLEM : investigates
    EXERCISE }o--o| PROBLEM : investigates
    PLAN }o--o| PROBLEM : investigates
    PLAN }o--o| READING : recommends
    PLAN |o--o{ ACTIVITY : defines
    LAB ||--o{ EXERCISE : schedules
    PLAN ||--o{ OUTCOME : defines
    PLAN ||--o{ CHECK : specifies
    EXERCISE |o--|{ ACTIVITY : defines
    EXERCISE }o--o{ CONCEPT : uses
    EXERCISE }o--o{ PRINCIPLE : uses
    EXERCISE }o--o{ COMPETENCY : requires
    EXERCISE ||--o{ CAPABILITY : requires
    EXERCISE }o--o{ CONSTRAINT : cites
    ACTIVITY }|--|{ OUTCOME : addresses
    ACTIVITY }o--o{ CONCEPT : uses
    ACTIVITY }o--o{ PRINCIPLE : uses
    ACTIVITY }o--o{ COMPETENCY : uses
    ACTIVITY ||--|{ OPERATION : defines
    OUTCOME }o--o{ CONCEPT : requires
    OUTCOME }o--o{ PRINCIPLE : requires
    OUTCOME }o--o{ COMPETENCY : requires
    OUTCOME }o--o{ COMPETENCY : targets
    OUTCOME ||--|| CRITERION : states
    CHECK }|--|{ OUTCOME : samples
    CHECK ||--o{ EVIDENCE : elicits
    CRITERION }o--o{ EVIDENCE : evaluates
    EVIDENCE }o--o{ COMPETENCY : informs
```

## Who maintains each link?

Maintain each recorded link at its source and derive the reverse lookup from it.

> **Example.**
> An activity names the outcomes it addresses.
> To find activities for an outcome, read those same links in reverse.

The [relationship reference](helpers/relationships.md) lists the source for each link.
Existing links include those recorded in drafts and pilots.
Proposed links have no explicit field yet.
Some relationships require judgment.

> **Example.**
> A reviewer decides which part of a criterion a student's work meets.

### Catalogue

Each [wiki article](../wiki/CONTRIBUTING.md#writing-a-topic-article) groups the terms it defines.
Use its `members` field to include terms defined elsewhere.
Catalogue backlinks, index entries and incidental mentions help readers navigate.

### Plans and assessment

A plan can pose a `question` and describe a `problem` shared across the week.
Keep cases specific to a session, activity or exercise with that material.
The directory ID (`PLAN-NN`) gives the teaching week as a two-digit number.
Prerequisites and competency targets use the plan’s `key`, which defaults to the directory ID.
To change the teaching order, move content within or between weekly plans.
Keep the directory IDs fixed.
A summary plan can omit the lists of activities, outcomes and checks.

> **Example — Lecture Polls.**
> In the [week 7 plan](plans/plan/PLAN-07/README.md#assessment-coverage), every detailed outcome has at least one activity and one check.
> Each activity and check names at least one outcome in that plan.

### Exercises and lab implementations

An [exercise](glossary.md#exercise) belongs to one lab and keeps its lab-local ID through renames.
Another lab can reuse the problem, tools and competencies in a separate exercise.
A draft explicitly lacks an implementation.
An implemented exercise identifies its directory in the lab revision pinned by the course.

The [lab exercise specification](helpers/README.md#schedule-an-exercise) owns the goal, prerequisites and locally identified activities.
Each activity gives a duration estimate, prompt, support, decisions, expected evidence and an ordered list of operations.
Distinguish choices supplied by the instructor from those students make, including who selects the evidence.
The lab maps exercise IDs to specs.
Ascending IDs give the recommended order.
Each exercise owns its time budget and supplies a starting state that students can reproduce independently.
The weekly plan combines the lecture and lab schedules.
It collects checks from each exercise, then submission checks from the lab, then any weekly quiz prompts.
Only scheduled activities contribute to planned coverage.
Follow their outcomes to find the relevant checks.

State only the capabilities required by that exercise in concrete, checkable terms.
Repeat a requirement in another exercise when needed.
The [lab exercise directory](labs/README.md#exercise-layout) specifies the reproducible version, including shared baseline, fixtures, patches, states, checks and reset as applicable.
Lecture demonstrations own their setup and fixtures.
Assessment criteria and checker materials own grading requirements and cases.

Review what students must understand to complete the task.
Compare the exercise’s assumptions with earlier teaching and practice.
Keep new learning in the activity’s teaching roles and explain which details the supplied interface hides.
An assumption adds no teaching coverage.
Remove complexity that serves no required capability or learning goal.

> **Example — Lecture Polls.**
> A supplied lookup lets students test whether a vote survives container replacement before they learn SQL.
> If students must choose the query filters themselves, the plan needs to teach that operation or show earlier preparation.

A tool enables a student to perform an operation.
Its presence alone cannot establish that the target system exposes the necessary state.
For each required capability, look for evidence that the pinned implementation and lab environment together provide it under the cited constraints.
Treat unverified support as an open question.
When a capability is missing, students may complete the task yet lack the evidence needed to demonstrate the outcome.

> **Example.**
> In the [persistence exercise](plans/plan/PLAN-03/brief.md#lab-03ex-03), a record can survive a database restart and still disappear when the container is replaced.
> A restart alone cannot verify the repair.

## How the course team judges an iteration

A [pain point](pain-points/README.md) (`PP-NNN`) records who experienced a difficulty and what happened as a result.
An engineering problem describes what students investigate.
A [risk](risks/README.md) (`RISK-NNN`) describes an uncertain event that could disrupt delivery, breach a binding limit (CON) or prevent success.
An assumption (ASM) states a premise the team can check.

Define the [threshold of success](threshold-of-success/README.md) by asking which failures would each make the iteration unacceptable.
Pair each failure with one mandatory SMART goal (`TOS-NNN`).
The iteration succeeds only if it meets every such goal.
An individual learning outcome supplies a standard for one student's work.
A course goal specifies how to judge results across students or across delivery sessions.

```text
Past difficulty ──supports──► Risk ──threatens──► Goal or constraint
       │                       ▲
       │                       │ mitigates
       └──motivates──► Decision┘
                          │
                          ├──► Plan and assessment ──► Check ──► Student work
                          │                                           │
                          └──► Delivery ──► Logs ──► Goal evaluation ◄┘
```

A course decision (CDR) explains the chosen response.
Track the work to implement it in Backlog.
Follow the [relationship reference](helpers/relationships.md#course-review) to find the evidence needed to judge its effects.

### Worked example — setup delays

The observations, outage, cache proposal, goals and counts below are hypothetical.
The time allocation comes from the current design.

1. **Observation and risk.**
   Suppose last year's lab notes show that three groups lost practice time waiting for downloads.
   Record the delay and lost time as a pain point.
   The notes alone cannot establish the cause.
   A future download service outage could leave groups unable to start lab 2.
2. **Response.**
   [CDR-004](course-decisions/cdr/CDR-004.md#lab-time) reserves most of lab 1 for setup and recovery.
   Under that allocation, [CON-007](constraints/con/CON-007.md) leaves 100 minutes per lab in labs 2–9 for investigation, repair and verification.
   A local cache could protect that time during an outage but would need testing after each release.
   If selected, the cache decision would cite the risk and goal and link the revised setup procedure.
3. **Delivery goal.**
   Failure means fewer than 90% of scheduled lab 2 groups can start investigation within five minutes of their scheduled start.
   Success requires at least 90% by that cutoff.
   Compare the timetable with the first successful readiness check per group.
   With complete logs, 18 of 20 groups on time would meet the goal.
   Timing alone cannot show whether the cache caused the result or whether students learned anything.
4. **Learning goal.**
   Suppose the team also requires at least 80% of enrolled students to independently select and explain the relevant stored row by the end of the changed-vote lab.
   Below 80% would miss the goal.
   Use the [changed-case check](#worked-example) to judge each student's observations, explanation and actual help against the relevant part of [CMP-012](competencies/cmp/CMP-012.md).
   Count each student once and keep absentees in the denominator.
   If 78 of 100 qualify, the iteration misses the threshold even though setup met its target.
   The planned prompt alone supplies no count.
