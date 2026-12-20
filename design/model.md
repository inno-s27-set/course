# SET course design model

A student runs a query and shows the right row.
What can we conclude?
That depends on who chose the row, what the student predicted and how they interpreted the result.

Use this model to connect what students practise to what we can assess.
Use the [glossary](glossary.md) to look up a term.

## How the parts fit together

Solid arrows show relationships described in the catalogues, teaching plans or assessment guidance, including records still marked **proposed**.
Dashed arrows show proposed links from individual teaching activities and outcomes to named OP and CMP records.
The Week 7 pilot records these proposed links for [activities](weeks/WEEK-07/README.md#operations-and-tools) and [outcomes](weeks/WEEK-07/README.md#competencies-practised).
It does not imply that every link is stored or checked automatically.

```mermaid
flowchart TD
    Topic -->|introduces| Concept
    Topic -->|applies| Principle
    Principle -->|relates| Concept
    Topic -->|covers| Operation
    Tool -->|enables| Operation
    Operation -->|supports| Competency
    Problem -->|motivates| Activity
    Activity -.->|uses| Operation
    Activity -->|practises| Outcome
    Outcome -.->|targets| Competency
    Check -->|addresses| Outcome
    Check -->|elicits| Evidence
    Criterion -->|guides judgment of| Evidence
    Evidence -->|can support a judgment about| Competency
```

## What students practise

In the [Containers example](topics/containers.md#example-investigation), students distinguish a named volume from a container’s writable layer.
These are [concepts](glossary.md#concept).
Students apply a [principle](glossary.md#principle) about the lifetime of each kind of storage to predict which files survive replacement.
They inspect the running container to check the assumptions behind their prediction.

A [topic](glossary.md#topic) gives an [operation](glossary.md#operation) its context.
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

An [activity](glossary.md#activity) gives students practice.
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
| Students study another subject                                        | Add a [topic guide](topics/README.md).                                                                                |
| Students use another client for the same action                       | Follow the [tool rules](tools/README.md#adding-a-record) and link it to the existing operation.                       |
| Students perform a new reusable action with an observable result      | Follow the [operation rules](operations/README.md#adding-a-record). Keep one-off instructions in the exercise.        |
| Students make a distinct decision independently                       | Apply the [competency inclusion rules](competencies/README.md#when-to-add-a-competency) before creating a CMP record. |
