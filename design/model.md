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
> In the [replacement investigation](delivery/verify-release.md#check-what-survives-container-replacement), students distinguish a named volume from a container’s writable layer.
> Students use the lifetime of each kind of storage to predict which files survive container replacement.
> They inspect the running container to check the assumptions behind their prediction.

An [activity](glossary.md#activity) organizes a stage of work.
Its [operations](helpers/README.md#activity-operations) describe one expected path through that work.
The activity supplies the situation and actor.
Lab operations can include guidance and troubleshooting for students and instructors.
Each operation describes an action, its expected result and any [tools](glossary.md#tool) used.
Students can take another path.
A successful result alone cannot establish which path they took.

Use the [operation contracts](operations.md) to distinguish staff demonstrations, student learning and checks.
For each operation, distinguish what students already need from what instruction introduces and what they practise.
All three roles can apply to concepts, principles and specific indicator levels of [competencies](glossary.md#competency).
A competency alone leaves proficiency unresolved.
Preparation reviews match the exact indicator and level and keep the guidance students receive separate from proficiency.
Read the actions in order.
An earlier introduction or practice can provide planned preparation for a later action.
A requirement without apparent preparation calls for review before treating it as expected entry knowledge.
The review infers exercise entry requirements from assumptions that precede any preparation within the exercise.
Teaching coverage leaves individual readiness open.

Competencies can draw on other competencies.

> **Example.**
> [Diagnosing a discrepancy](competencies/cmp/diagnose-discrepancy.md) can draw on reproduction and tracing.
> Students can also explain a failure from supplied traces.

## What students should retain

Read the [knowledge expectations](curriculum/knowledge.md) independently of the weekly schedule.
Record SET targets in [knowledge.ncl](curriculum/knowledge.ncl).
Pass the [registry](registry.ncl) record to `propose` for a trial expectation.
When writing a decision directly, pass the concept or principle record in `item`.
The knowledge index uses its ID to join decisions to scheduled activities.
Keep the definition in the wiki and use the existing [indicator expectations](curriculum/expectations.md) for competency proficiency.
Derive tool use from the exact indicator levels on each operation.

Use one row per item in the `decisions` array.
Mark a trial expectation with `proposed = true` so the [progression review](views/progression.md#knowledge) labels it until the team adopts or revises it.
Omit an undecided item or set `expectation = "pending"` to flag it for discussion.
Use `"excluded"` when the team has decided to use the item only as background.
For a target, list every intended performance once in `expectation`.
The actions are independent.
Selecting Apply leaves Recall open.
The [contract](curriculum/knowledge-contract.ncl) checks the list when you run `nickel export design/curriculum/knowledge.ncl` from the repository root.

| Performance             | What the student contributes                                                           |
| ----------------------- | -------------------------------------------------------------------------------------- |
| Recognize (`recognize`) | Identify an instance or select a matching statement from supplied alternatives.        |
| Recall (`recall`)       | Retrieve a fact, definition or rule without the answer in view.                        |
| Explain (`explain`)     | Give a reason or describe a relationship in their own words.                           |
| Apply (`apply`)         | Use the concept or rule to decide what to do or predict a result in a particular case. |

For each [operation](operations.md#references-and-coverage), record the action where the student needs it (`requires`), attempts it (`practises`) or shows it for judgment (`assesses`).
A concept or principle can appear under several actions in the same operation.
Keep each item and action pair in a single relationship.
An introduction names the items students encounter without claiming a student performance.

> **Example — Lecture Polls.**
> Students must remember which update counts before predicting the tally after a voter changes their choice.
> The prediction requires recall and practises application.
> Asking students to justify it adds practice explaining the rule.

The export pairs each decision with the uses collected from the weekly plans.
Read `by-id` with the canonical ID to find the item's `requires`, `introduces`, `practises` and `checks` arrays.
An empty array means no use was mapped for that role.
In `introduces`, an empty `actions` array means exposure.
Every operation that requires, practises or assesses knowledge names at least one action for each item.
Broad teaching links can still leave the action unresolved.
Keep every solution step in `checks` and use `check-sources` to count each question once for the item.
The `order` array lists authored decisions first, then items without a decision in order of first scheduled occurrence.
Those items have no `expectation` field.

### Worked example — container storage

Suppose a container writes votes to a named volume mounted at `/data`.
A replacement can read those votes if it mounts the same volume and reads the same file.
These prompts illustrate each action for the concept and the principle.

| Action    | Named volume                                                               | Reuse of mounted data                                                                   |
| --------- | -------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Recognize | Point to the named volume in a mount listing.                              | Select the diagram that shows a replacement reusing the original data.                  |
| Recall    | Define a named volume from memory.                                         | State the condition for reusing the votes without consulting the rule.                  |
| Explain   | Explain how the volume name differs from the path inside the container.    | Explain why keeping the path alone cannot guarantee access to the votes.                |
| Apply     | Given two mount listings, determine whether the containers share a volume. | Predict which votes a replacement sees when it mounts an empty volume at the same path. |

The [hypothetical decisions](helpers/fixtures/knowledge.ncl) include these two rows.

```nickel
{ item = r.concepts.named-volume, expectation = ["recognize", "explain"] },
{ item = r.principles.replacement-reuses-mounted-data, expectation = ["explain"] },
```

Suppose the only exercise asking students to explain reuse is removed.
The principle still has an Explain target, now without matching practice.
A harder check prints the rule and asks students to predict the result and justify it.
Count both Apply and Explain for that check.
The printed rule leaves unaided Recall untested, and the authored target stays `["explain"]`.
The item and its actions suffice without a separate outcome ID or description.

## How teaching and assessment connect

The [weekly plan](views/schedule.md) organizes time around [problems](glossary.md#problem).

> **Example — Lecture Polls.**
> [A changed vote leaves the tally unchanged](../lectures/lecture-07/session.ncl).
> The [browser comparison](delivery/trace-vote.md#compare-the-vote-exchange-with-the-results-page) asks whether the page agrees with the server.
> The [stored vote investigation](plans/plan/PLAN-07/brief.md#exlab-07ex-02) asks what the stored choices imply.
> Either question could also help investigate a different problem.

Describe the [problem](helpers/README.md#define-a-problem) where students encounter it.
Each activity can ask a different question about the same observations.
The plan schedules the exercises students will work on.

Each competency indicator defines [course-wide expectations](curriculum/expectations.md) for entry, minimum and target proficiency.
Each expected knowledge item names the cognitive actions students should perform.
A proficiency level describes what students do with the available help.

In each [weekly plan](helpers/README.md#weekly-intent), instructors declare the preparation they accept without verification in `inputs.assumed` and the intended performance in `outcomes.expected`.
These decisions survive changes to the schedule.
The generated [weekly learning outcomes](plans/plan/PLAN-07/evidence.md#weekly-learning-outcomes) group student actions by the exact indicator levels they practise.
The problem and operation supply the context.
An operation can practise several levels, introduce another skill and require prior knowledge.
The [progression review](views/progression.md) keeps these roles separate so a prerequisite or demonstration cannot count as practice.

A [check](glossary.md#check) gives someone a chance to observe a performance or inspect a result.
Choose its levels independently from the operation using the prompt, permitted help and [evidence](glossary.md#evidence).
Use the indicator’s performance description and the exercise’s criteria to judge what the evidence supports.
A check’s limit identifies what remains unverified.

> **Example — Lecture Polls.**
> In [Week 7](plans/plan/PLAN-07/evidence.md#operations-and-tools), students adapt a query and repeat it after a vote changes.
> They practise [comparing rows](competencies/cmp/inspect-stored-state.md) at Intermediate.
> The guided question permits a supplied lookup, so it samples Basic comparison.
> Matching the request to the event is a separate judgment.

Each complete exercise ends with one [checkpoint](assessment/assessment.md#exercise-checkpoints) after its final operation.
The exercise reference identifies the checkpoint.
Its ordered questions share one opportunity for a visit and add no scheduled minutes.
A TA may ask any published question.
The two required visits and grading rules stay the same regardless of question count.
A draft without questions has an incomplete checkpoint and supplies no assessment evidence.
Each quiz question counts once at the start of the scheduled quiz.
Submission grading is specified separately.

> **Example — Service recovery.**
> Scheduling `recovery-demo` in Lab 03, exercise 02 gives it the ID `CHECK@LAB-03//EX-02//recovery-demo`.
> Reordering the questions leaves this ID unchanged.

List what each [solution operation](operations.md#field-reference) can reveal in `assesses`.
Without an explicit level, proficiency remains unresolved.
Judging individual attainment requires the student’s response and a record of help received.

> **Example — Lecture Polls, week 7 pilot.**
> Each voter contributes only their latest choice in a poll.
> The [API grading cases](assessment/assessment.md#week-7-counting-checks) verify the deployed counts.
> Students explain the erroneous allocation in a local replay.
> The deployed API check is a separate grading requirement.
> Running the check shows which counts the API actually returns.
> The result leaves open whether the student used a debugger or inspected a stored choice.

To judge a competency, compare the evidence with the expected performance and account for any help the student received.
Whether every student must demonstrate that competency is a [separate assessment decision](assessment/competency-evidence.md#what-the-exam-can-establish).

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
   That explanation and the two observations support [CMP:inspect-stored-state](competencies/cmp/inspect-stored-state.md).
   If a tutor supplied the filters, the same rows leave the student's ability to select the relevant case untested.

## Reading teaching coverage

### Roles and first use

Read each item in context, even when an operation has a single overall role.

- **Mention** when a term appears without requiring understanding.
  Give no teaching credit.
- **Introduce** when instruction explains what the item means and why it matters.
- **Demonstrate** when someone models an application.
  Existing `introduce` and `introduces` records can cover either explanation or demonstration.
  Preserve both when evidenced and leave the form unspecified when the source cannot distinguish them.
- **Practise** when students attempt a performance (`practise` or `practises`).
  In `guided` practice, instruction supplies the relevant decisions or helps students make them.
  In `independent` practice, students make those decisions themselves.
- **Assume** when students need prior knowledge (`assume` or an operation’s `requires`).
  This gives no teaching credit.
- **Check** when a prompt elicits evidence.
  Count only the items and levels the prompt samples.

Record the first student use, including practice and checks, separately from the first demand for prior knowledge.
Explanation, demonstration and supported practice can teach.
A first guided attempt can teach one item while assuming another.
Even an explanation can require prior knowledge.

For practice and checks, distinguish [guided practice](glossary.md#guided-practice) from [independent work](glossary.md#independent-work).
Describe planned help in lab instructions and guidance, lecture activity `support` and the limits of each check.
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
Compare [exercise prerequisites](views/preparation.md) with earlier teaching and [trace a handler lookup](helpers/README.md#trace-exercise-prerequisites) from the lab schedule.

### Where and when teaching counts

- **Wiki and readings.**
  A wiki page makes material available.
  For an explicitly assigned passage, count its explanation or demonstration at scheduled completion and review what readers must already understand.
- **Lectures and labs.**
  Both can explain, demonstrate, offer practice and assume prior knowledge.
  Exercise checkpoints record what students demonstrate.
  Lab instructions can teach a procedure immediately before students perform it.
- **Outside class.**
  Finishing a lab continues the same exercise.
  Quiz revision revisits material already encountered.
  Neither creates a separate homework event.
- **Quizzes and exams.**
  For each quiz question, identify the reasoning, decisions and tools the question requires.
  Exam criteria guide grading separately.
  Follow the [assessment plan](assessment/assessment.md) for quiz scope.
- **Software Project.**
  Identify when the course relies on prior experience and cite evidence for its scope.
  Record justified entry expectations separately from what a diagnostic actually verifies.

Keep planned opportunities separate from evidence in authored materials.
Compare each demand with strictly earlier opportunities, respecting exercise entry and the order of operations.
Unordered links within an activity cannot prove that teaching came first.

Trace direct and indirect requirements through concepts, principles, competencies and tools using canonical identities.
Cite the source and reason for each dependency.
Distinguish what the item itself requires from what the operation requires given the help supplied.
Activity order alone establishes no knowledge dependency.
Flag cycles and uncatalogued items for review.

> **Example.**
> Running a supplied `curl` command may require only terminal use.
> Choosing the destination also requires students to identify the host and published port.
> Trace these requirements to the choice, since the tool name alone cannot establish them.

### Recording prerequisite evidence in Nickel

Follow the [coverage contracts](curriculum/coverage-types.ncl) and [source guide](curriculum/reviews/README.md).
Pass the [whole registry record](helpers/README.md#shared-nickel-registry) in each resolved `item` field.
The export helper selects the ID after validation.

> **Example.**
> For `item = r.competencies.verify-deployment`, the first requirement uses `item = r.concepts.revision-identity`.

Derive teaching and demands from the schedule.
Missing mappings leave coverage unknown.

- Record shared prerequisites on the wiki term and SET prerequisites in [competencies.ncl](curriculum/competencies.ncl).
  Keep local demands on the operation that requires them.
  The enclosing exercise and operation supply their IDs.
  Use `locator` for a passage in the same file.
  Describe the supplied help and classify guidance by who makes the decision.
  Split records if guidance differs between decisions.
  Each requirement names the prerequisite, performance, source and reason.
  Use `{ unresolved = "description" }` for an uncatalogued prerequisite and keep its path open for review.
- Declare assumed inputs in the [weekly plan](helpers/README.md#weekly-intent).
  Reference scoped predictions from the [assumptions catalogue](assumptions/coverage.ncl).
  Keep observations with their source and identify the sampled learners, action and support.
- In `reading-evidence`, cite the assignment and exact passage and schedule completion.
  Check schedule references against the plan before inferring order.

> **Example.**
> Observing one partner run a supplied command verifies only that action for that partner.
> The other partner’s ability to select the command remains unknown.

### Was the item introduced and was preparation sufficient?

Judge each demand separately, including later demands after a covered first use.
Planned opportunities cannot establish mastery.

1. **Introduction.**
   Report **earlier** for prior introductory teaching in the same evidence stream.
   Practice alone cannot establish an introduction.
   Otherwise report **unknown** and show any later teaching found.
   List introduced items without use separately from other unused items.
2. **Preparation.**
   Compare earlier opportunities with the performance required, including the support available during assessment.
   Recognition needs meaningful exposure and explanation needs an account of how or why something works.
   A supplied procedure can suffice for immediate execution.
   Independent application needs relevant practice.
   For a changed case, look for earlier opportunities to make the relevant decisions.
   Report **sufficient** for a matching earlier opportunity and **unknown** otherwise.
   This describes the opportunity.
   Individual attainment requires student evidence.

An introduction without mapped use invites review.
Before inferring a gap, trace the sources from course start through the demand and resolve missing materials, identity, timing and support.

## How the parts fit together

A topic groups material.
To find when students use it, start with the operation or check in a weekly plan and read the week number from its [plan ID](plans/README.md).
A link to a guide tells readers where to look.
It says nothing about which parts students encounter.

For each scheduled activity, check whether the pinned lab and its environment let students perform the operations and observe the expected results.
Each activity belongs to either the exercise or the plan.
Each operation belongs to exactly one activity or one check.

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
    OPERATION }o--o{ CONCEPT : assesses
    OPERATION }o--o{ PRINCIPLE : assesses
    ACTIVITY }o--o| PROBLEM : investigates
    EXERCISE }o--o| PROBLEM : investigates
    PLAN }o--o| PROBLEM : investigates
    PLAN }o--o| READING : recommends
    PLAN |o--o{ ACTIVITY : defines
    LAB ||--o{ EXERCISE : schedules
    PLAN ||--o{ CHECK : specifies
    EXERCISE |o--|{ ACTIVITY : defines
    EXERCISE }o--o{ CONCEPT : uses
    EXERCISE }o--o{ PRINCIPLE : uses
    EXERCISE }o--o{ CONSTRAINT : cites
    ACTIVITY }o--o{ CONCEPT : uses
    ACTIVITY }o--o{ PRINCIPLE : uses
    ACTIVITY }o--o{ COMPETENCY : uses
    ACTIVITY |o--|{ OPERATION : defines
    COMPETENCY ||--|{ INDICATOR : defines
    INDICATOR ||--|{ PROFICIENCY_LEVEL : describes
    OPERATION }o--o{ PROFICIENCY_LEVEL : requires
    OPERATION }o--o{ PROFICIENCY_LEVEL : introduces
    OPERATION }o--o{ PROFICIENCY_LEVEL : practises
    CHECK |o--|{ OPERATION : specifies
    OPERATION }o--o{ PROFICIENCY_LEVEL : assesses
    CHECK ||--o{ EVIDENCE : elicits
    CRITERION }o--o{ EVIDENCE : evaluates
    EVIDENCE }o--o{ COMPETENCY : informs
```

## Who maintains each link?

Maintain each recorded link at its source and derive the reverse lookup from it.

> **Example.**
> An operation names the indicator levels it practises.
> To find practice for an indicator level, read those links in reverse.

The [relationship reference](#relationship-reference) lists the source for each link.
Existing links include those recorded in drafts and pilots.
Proposed links have no explicit field yet.
Some relationships require judgment.

> **Example.**
> A reviewer decides which part of a criterion a student's work meets.

### Entity types and identity

A full definition carries `entity-type` when the course can address it independently, including by a local key or a directory.
Omit the field when authoring. The defining contract supplies the default and rejects conflicting values.
Scheduling can qualify an ID without changing the type or making a local key globally unique.
The [course registry](registry.ncl) preserves the types on definitions.

| Exported `entity-type`         | Owning contract                                     | Identity scope                                                  |
| ------------------------------ | --------------------------------------------------- | --------------------------------------------------------------- |
| `Plan`                         | [plan.ncl](plans/plan.ncl)                          | Weekly directory `PLAN-NN`                                      |
| `Lecture`                      | [contracts.ncl](contracts.ncl)                      | [Lecture session](plans/session.ncl) for the week               |
| `Slide`                        | [contracts.ncl](contracts.ncl)                      | Slide key within the lecture                                    |
| `LectureActivity`              | [contracts.ncl](contracts.ncl)                      | Activity key within the plan                                    |
| `Lab`                          | [lab.ncl](labs/lab.ncl)                             | Lab directory, scheduled as `LAB-NN`                            |
| `Exercise`                     | [exercise.ncl](labs/exercise.ncl)                   | Exercise key within the lab, including [drafts](labs/draft.ncl) |
| `LabActivity`                  | [contracts.ncl](contracts.ncl)                      | Activity key within the exercise                                |
| `Quiz`                         | [quiz.ncl](assessment/quiz.ncl)                     | Course quiz ID `QUIZ-NN`                                        |
| `Check`                        | [contracts.ncl](contracts.ncl)                      | Check key within its quiz or exercise                           |
| `Operation`                    | [contracts.ncl](contracts.ncl)                      | Step key within its activity or check                           |
| `Topic`                        | [contracts.ncl](../wiki/contracts.ncl)              | Wiki topic path                                                 |
| `Concept`, `Principle`, `Tool` | [contracts.ncl](../wiki/contracts.ncl)              | Term key within its topic and kind                              |
| `Example`                      | [contracts.ncl](../wiki/contracts.ncl)              | Worked investigation key within the wiki                        |
| `Competency`                   | [competency.ncl](competencies/competency.ncl)       | Course competency `CMP:<key>`                                   |
| `Indicator`                    | [competency.ncl](competencies/competency.ncl)       | Indicator key within a competency                               |
| `IndicatorLevel`               | [competency.ncl](competencies/competency.ncl)       | Level name within an indicator                                  |
| `WeeklyTarget`                 | [competencies.ncl](curriculum/competencies.ncl)     | Plan key in `targets`                                           |
| `FinalCriterion`               | [competencies.ncl](curriculum/competencies.ncl)     | Criterion ID within `final`                                     |
| `CoverageClaim`                | [coverage-types.ncl](curriculum/coverage-types.ncl) | Local key in [background claims](assumptions/coverage.ncl)      |
| `WorkloadScenario`             | [scenarios.ncl](studies/ta-workload/scenarios.ncl)  | Scenario name within the TA workload study                      |
| `Assumption`                   | [assumption.ncl](assumptions/assumption.ncl)        | Course premise `ASM:<key>`                                      |
| `Constraint`                   | [constraint.ncl](constraints/constraint.ncl)        | Course limit `CON:<key>`                                        |
| `Risk`                         | [risk.ncl](risks/risk.ncl)                          | Course risk `RISK:<key>`                                        |
| `PainPoint`                    | [pain-point.ncl](pain-points/pain-point.ncl)        | Recorded difficulty `PP:<key>`                                  |
| `SuccessThreshold`             | [tos.ncl](threshold-of-success/tos.ncl)             | Iteration goal `TOS:<key>`                                      |
| `CourseDecision`               | [decision.ncl](course-decisions/decision.ncl)       | Course decision `CDR:<key>`                                     |

A wiki term’s `kind` determines its type. Quiz questions and checkpoint checks both export `Check` and retain their assessment method in `kind`.
A named coverage claim describes assumed preparation. A plan can also supply anonymous background without a tag.
An `Assumption` records a course premise to verify.

Keep compact links, teaching maps and generated indexes in their existing forms.
Knowledge expectations, prerequisite edges, evidence annotations, check classifications and progression rows describe relationships to existing items.
Their target IDs and scope labels identify what the relationship concerns.
Profiles and gaps hold text. Shared workload arrivals and timing groups supply parameters for the named scenarios.
Plan inputs and outcomes, defense timings, checkpoints, guidance, troubleshooting, student text and document sections group properties of their owners.
Embedded problems retain their `kind` and have no independent identity.

### Catalogue

Each [wiki article](../wiki/CONTRIBUTING.md#writing-a-topic-article) groups the terms it defines.
Use its `members` field to include terms defined elsewhere.
Catalogue backlinks, index entries and incidental mentions help readers navigate.

### Plans and assessment

A lecture can pose a `question` and a plan can describe a `problem` shared across the week.
Keep cases specific to a session, activity or exercise with that material.
The directory ID (`PLAN-NN`) gives the teaching week as a two-digit number.
Prerequisites and the Software Project mapping use the plan’s `key`, which defaults to the directory ID.
To change the teaching order, move content within or between weekly plans.
Keep the directory IDs fixed.
A summary plan can omit the lists of activities and checks.

> **Example — Lecture Polls.**
> The [week 7 plan](plans/plan/PLAN-07/evidence.md#assessment-coverage) separates the replay demonstration from the API checks.
> Only the demonstration asks for an explanation of the extra row.

### Exercises and lab implementations

An [exercise](glossary.md#exercise) belongs to one lab and keeps its lab-local ID through renames.
Another lab can reuse the problem, tools and competencies in a separate exercise.
A draft explicitly lacks an implementation.
An implemented exercise identifies its directory in the lab revision pinned by the course.

The [lab exercise specification](helpers/README.md#schedule-an-exercise) owns the goal and locally identified activities.
Each activity gives a duration estimate, a task and an ordered list of operations.
Each operation describes an action and its observable result.
Distinguish choices supplied by the instructor from those students make, including who selects the evidence.
The lab maps exercise IDs to specs.
Ascending IDs give the recommended order.
Each exercise owns its time budget and supplies a starting state that students can reproduce independently.
The weekly plan combines the lecture and lab schedules.
It schedules exercise checkpoints and links to any opening quiz.
Only scheduled activities contribute to planned coverage.
Compare practised and assessed levels directly and review each check’s conditions.

Describe the required software behavior in the task and its observable results.
The [lab exercise directory](labs/README.md#exercise-layout) specifies the reproducible version, including shared baseline, fixtures, patches, states, checks and reset as applicable.
Lecture demonstrations own their setup and fixtures.
Assessment criteria and checker materials own grading requirements and cases.

Review what students must understand to complete the task.
Compare the exercise’s assumptions with earlier teaching and practice.
Record new learning on the relevant operations and explain which details the supplied interface hides.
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
> In the [persistence exercise](plans/plan/PLAN-03/brief.md#exlab-03ex-03), a record can survive a database restart and still disappear when the container is replaced.
> A restart alone cannot verify the repair.

## How the course team judges an iteration

A [pain point](pain-points/README.md) (`PP:<key>`) records who experienced a difficulty and what happened as a result.
An engineering problem describes what students investigate.
A [risk](risks/README.md) (`RISK:<key>`) describes an uncertain event that could disrupt delivery, breach a binding limit (CON) or prevent success.
An assumption (ASM) states a premise the team can check.

Define the [threshold of success](threshold-of-success/README.md) by asking which failures would each make the iteration unacceptable.
Pair each failure with one mandatory SMART goal (`TOS:<key>`).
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
Follow the [relationship reference](#course-review) to find the evidence needed to judge its effects.

### Worked example — setup delays

The observations, outage, cache proposal, goals and counts below are hypothetical.
The time allocation comes from the current design.

1. **Observation and risk.**
   Suppose last year's lab notes show that three groups lost practice time waiting for downloads.
   Record the delay and lost time as a pain point.
   The notes alone cannot establish the cause.
   A future download service outage could leave groups unable to start lab 2.
2. **Response.**
   [CDR:allocate-lab-time](course-decisions/cdr/allocate-lab-time.md#lab-time) reserves most of lab 1 for setup and recovery.
   Under that allocation, [CON:investigation-time](constraints/con/investigation-time.md) leaves 100 minutes per lab in labs 2–9 for investigation, repair and verification.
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
   Use the [changed-case check](#worked-example) to judge each student's observations, explanation and actual help against the relevant part of [CMP:inspect-stored-state](competencies/cmp/inspect-stored-state.md).
   Count each student once and keep absentees in the denominator.
   If 78 of 100 qualify, the iteration misses the threshold even though setup met its target.
   The planned prompt alone supplies no count.

## Relationship reference

Use the [model diagram](#how-the-parts-fit-together) to trace relationships across records.
Find a link below by its starting entity.
The **Source** column identifies where to maintain the link or which judgment it requires.
Derive the reverse lookup in the last column from that source, even when an index or example repeats the link.

Keep the starting situation, goal, decisions, observable result and variations in the [exercise record](helpers/README.md#schedule-an-exercise).
Record minutes, prompts, support and evidence choices in the exercise specification for lab work and in the [lecture session](../lectures/lecture-07/session.ncl) and its material for lecture activities.
Describe supplied choices in the activity’s task or the exercise instructions.
[Split activities](helpers/README.md#schedule-an-exercise) when the decision, support, working state or expected evidence changes.

- **Existing** describes current records, including draft plans and proposed catalogue entries.
- **Proposed** describes a link the current format does not capture explicitly.
- **Judgment** requires a person to interpret evidence.

| Link                                                                    | Meaning                                                                                      | Source                                                                                                              | Derived inverse                                |
| ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| Lab schedules exercise                                                  | A scheduled exercise supplies its local activities and checkpoint once.                      | [Schedule entry](helpers/README.md#schedule-an-exercise) in `lab.ncl`                                               | Order and exercise-owned time budget           |
| Lecture activity uses concept, principle or competency                  | Give a role for learning that spans the activity.                                            | Optional `activities[].teaching`                                                                                    | Activities by role                             |
| Activity defines operation                                              | One expected sequence per activity. Each action belongs to that activity alone.              | Ordered [operations](helpers/README.md#activity-operations) in `activities[].operations`                            | Owning activity and position                   |
| Operation requires, introduces or practises knowledge or an exact level | Separate prior learning and exposure from student practice.                                  | Knowledge and levels in `requires`, `introduces` and `practises`                                                    | Scheduled actions by learning item and role    |
| Check assesses a knowledge action or an exact level                     | The prompt can reveal this performance under the stated conditions.                          | Solution operations with explicit `assesses`, guidance and limitations                                              | Checks by knowledge action or indicator level  |
| Check elicits evidence                                                  | A student may produce observations or explanations.                                          | The question’s `expected` field describes what to seek. Actual evidence comes from the demonstration or submission. | Check that prompted an observation             |
| Criterion evaluates evidence                                            | Decide which part of the standard the observation meets.                                     | Judgment against the indicator descriptor and the task conditions                                                   | Evidence considered for a criterion            |
| Evidence informs competency                                             | Decide what the student demonstrated with the help received.                                 | Judgment using the CMP's expectations and the observed work                                                         | Evidence supporting a competency judgment      |
| Exercise cites constraint                                               | Cite any applicable limits and explain their effect. Each limit can apply to many exercises. | Pilot links from each exercise to [course constraints](constraints/README.md)                                       | Exercises to review when a limit changes       |
| Exercise requires prior learning                                        | Infer what students need before the first activity from their ordered actions.               | Activity assumptions and operation learning records                                                                 | Exercises relying on an item                   |
| Plan schedules activities and checks                                    | Combine the lecture and lab schedules with the quiz link.                                    | Plan, lecture session, lab and exercise records                                                                     | Owning week                                    |
| Plan recommends reading                                                 | A page supplies background.                                                                  | Optional instructor `notes` path and wiki `readings`                                                                | Plans pointing to a page                       |
| Week identifies plan                                                    | Each teaching week has one plan.                                                             | `PLAN-NN` uses the two-digit week number.                                                                           | Weekly plan                                    |
| Principle relates concepts                                              | The rule depends on these distinctions.                                                      | Existing concept links in the principle statement                                                                   | Principles using a concept                     |
| Problem motivates teaching                                              | Use the observations available to students at this point.                                    | [Local problem](helpers/README.md#define-a-problem) in a plan, session, exercise or lecture activity                | Evaluated occurrences and their locations      |
| Lecture activity or check requires software                             | State what the activity needs or why it needs none.                                          | `software-need` or `no-software` on the activity                                                                    | Demonstrations and draft exercises to rehearse |
| Check requires software                                                 | Keep grading cases with the assessment or checker.                                           | `software-need` or `no-software` on the check                                                                       | Checks affected by a change                    |
| Rehearsal tests an activity                                             | Evidence applies to the tested revision and environment.                                     | `rehearsal.observations` in the plan’s review, keyed by activity ID                                                 | Missing activity results                       |
| Tool enables operation                                                  | Students can perform the action with this tool.                                              | Tools declared by the exact indicator levels on the operation                                                       | Operations available with a tool               |
| Topic groups concept or principle                                       | The article defines or explicitly includes the term. An item may belong to several topics.   | [Wiki article](../wiki/CONTRIBUTING.md#writing-a-topic-article) definitions and `members` references                | Topics for an item                             |

### Course review

Maintain each link at its source and derive the inverse by finding references to the target.
These links can be many-to-many.
A past difficulty need not generate a risk, and an operational goal needs no competency.
See the [setup example](#worked-example--setup-delays).

| Link                                         | Meaning                                                                           | Source                                                          | Derived inverse                                       |
| -------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------- | ----------------------------------------------------- |
| TOS cites PP                                 | The difficulty helps explain why failure matters.                                 | [Goal](threshold-of-success/README.md) rationale                | Goals motivated by a pain point                       |
| TOS concerns CMP                             | The goal measures a specified aspect of performance across students.              | Goal definition                                                 | Goals involving a competency                          |
| TOS specifies check or delivery record       | Identify the planned prompt and criterion or the operational measurement.         | Goal collection procedure                                       | Goals relying on a check or delivery record           |
| TOS cites observed evidence                  | Aggregate individual judgments or actual delivery observations for the iteration. | Judgment in the dated goal evaluation                           | Evaluations using a result                            |
| RISK cites PP or ASM                         | A past difficulty supports concern or a premise affects exposure.                 | [Risk](risks/README.md) assessment                              | Risks to revisit after a correction or premise check  |
| RISK threatens TOS or CON                    | The event could prevent success or breach a limit.                                | Risk impact                                                     | Risks to a goal or constraint                         |
| CDR cites PP, advances TOS or mitigates RISK | Explain what motivated the choice and its intended effects.                       | [Decision](course-decisions/README.md) context and consequences | Decisions responding to a difficulty, goal or risk    |
| CDR shapes plan, delivery or assessment      | Identify where the choice takes effect.                                           | Decision consequences                                           | Decisions behind a plan, procedure or assessment rule |
| CON cites PP                                 | Explain why the limit matters alongside its binding basis.                        | [Constraint](constraints/README.md) rationale                   | Constraints informed by a difficulty                  |
| CON derives from CDR                         | A chosen allocation determines a limit.                                           | Derived constraint's premises                                   | Limits to reconsider if the choice changes            |

## Counting teaching evidence

| Role        | What counts                                                                                                            |
| ----------- | ---------------------------------------------------------------------------------------------------------------------- |
| Mention     | Naming an item or using a tool incidentally earns no teaching credit.                                                  |
| Introduce   | Explain meaning and purpose. Legacy introductions may also represent demonstrations.                                   |
| Demonstrate | Model an application.                                                                                                  |
| Practise    | Students apply the item. Guided practice supplies or supports decisions. Independent practice leaves them to students. |
| Assume      | Require prior knowledge without teaching it.                                                                           |
| Check       | Elicit evidence only for the sampled action.                                                                           |

### Locations

| Location         | How to count evidence                                                                                         |
| ---------------- | ------------------------------------------------------------------------------------------------------------- |
| Wiki             | Availability, membership and links alone earn no credit.                                                      |
| Assigned reading | Count the assigned explanation or demonstration at scheduled completion and trace its prerequisites.          |
| Lecture or lab   | Either can teach. Respect exercise entry and ordered operations. Unordered links cannot establish precedence. |
| Outside class    | Finishing an exercise continues it. Revision revisits earlier work.                                           |
| Exercise or quiz | Match prior opportunities to the reasoning and tools each question checks.                                    |
| Exam             | Record assumptions separately from grading criteria.                                                          |
| Software Project | Separate justified expectations from observations within their recorded scope.                                |
