# Using architecture to investigate a failure

Student reading and examples in [Client-server architecture](../../wiki/architecture.md).
Worked investigation in [A greenhouse at 20 °F](../../wiki/examples/wrong_temperature.md).

## Worked example

Use this proposed diagram for [the boundary trace](#proposal--locate-the-first-wrong-result-on-a-request-path).
Assume the owner can read results after closure.
The pilot specifies student visibility and leaves this teacher view to be verified.
Arrows show calls.
Results travel back along the same path.
The three middle components share one backend process.

```text
Teacher browser ──HTTP──▶ Handler ──call──▶ Counting service ──call──▶ Repository ──SQL──▶ Database
   render                 encode              tally choices             select rows        store votes
```

Only Ana and Ben voted in poll 17.
Both started on A and Ana switched to B before closure.
Predict what crosses each boundary when the teacher refreshes.
Follow one isolated request on the same local build with a fixed fixture.
Locate the handler from the requested route and step through its calls.

| Observation on the return path       | Expected     | Example trace |
| ------------------------------------ | ------------ | ------------- |
| Current rows returned to the service | Ana B, Ben A | Ana B, Ben A  |
| Service result at the handler        | A = 1, B = 1 | A = 1, B = 1  |
| Encoded handler body for poll 17     | A = 1, B = 1 | A = 2, B = 0  |
| Fresh HTTP body and settled page     | A = 1, B = 1 | A = 2, B = 0  |

The first disagreement lies between the handler receiving the correct pair and producing its body.
Inspect the response mapping.
The trace narrows the search without identifying a particular line.
What if the handler receives A = 2, B = 0 despite correct repository rows?
Follow the service calculation from those rows to its return value.

[Week 7](plan/PLAN-07/README.md#teaching-links) shares page inspection, source navigation and debugger practice across topics.
Its voting walkthrough leaves the proposed diagram interpretation unassessed.

## Teaching notes

Course staff provide and maintain the diagrams and requirements.
Students use them to investigate a running system.
Independent architecture audits, documentation maintenance and designing a new architecture are outside SET.

## Proposed teaching and assessment for agreed outcomes

Use one question throughout the lesson.
How does a teacher's request for a poll result become a number on screen?
Start with a diagram, follow one real request and zoom into the backend only when the investigation reaches it.
Contrast the layered implementation with a small handler that performs a query directly.
Discuss navigation, testing and the cost of extra indirection.
Leave framework wiring and dependency injection internals outside the lesson.

| Outcome                                             | Revised Bloom level | Lab practice                                                                                             | Individual check                                                                                  |
| --------------------------------------------------- | ------------------- | -------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| A. Identify components and explain responsibilities | Understand          | Point to the component that displays, computes or stores each value.                                     | Match a responsibility to a component in a written quiz.                                          |
| B. Read an architecture diagram                     | Understand          | Follow a labeled arrow and explain its direction using the legend.                                       | Select the interaction supported by a supplied diagram.                                           |
| C. Explain communication and storage                | Understand          | Compare a response with stored votes.                                                                    | Identify which values cross the API and which persist in the database.                            |
| D. Locate code by responsibility                    | Apply               | Navigate from the documented route to the handler and counting logic.                                    | Proposed lab spot check — locate the corresponding code for a second route and show it to the TA. |
| E. Trace a request across components                | Analyze             | Match the poll ID across browser, service and database observations.                                     | Proposed lab spot check — trace a second request and justify which observations belong together.  |
| F. Explain backend responsibilities                 | Understand          | Annotate a supplied call sequence orally using handler, service, repository and domain responsibilities. | Match short excerpts to their roles in this implementation.                                       |
| G. Explain the benefits and costs of separation     | Understand          | Compare changing the counting rule in two supplied implementations.                                      | Select the supported explanation of what becomes easier to test and what takes more navigation.   |

D and E can share one spot check.
Measure TA time before committing to this format.
A quiz about where to look gives limited evidence that a student can navigate a running system.

## H1 as a quiz variant of B and C

Supply a diagram specifying that all vote changes go through the API.
The question explicitly states that a faulty build sends a request from the browser directly to the storage service.
Ask which documented interaction rule the trace violates.
Credit recognition of the bypass.
Students need neither audit the repository nor correct the diagram.

## Quiz variant on conflicting requirements

The following rules are illustrative and local to this question.

- R1 — Only the owner may close a poll.
- Proposed R2 — Any teacher may close any open poll.

Jo owns an open poll.
Kim is another teacher.
Can R2 be added while keeping R1 unchanged?

1. Yes, because the teacher is authenticated.
2. Yes, because the newer proposal automatically supersedes R1.
3. No, because R1 forbids Kim to close Jo’s poll and R2 permits it.
4. No, because accepted requirements can never change.

Credit option 3.
A team could negotiate a revision to R1 before accepting R2.
The item assesses recognition of a contradiction under given rules.
It leaves the policy decision to stakeholders.

## Proposal — Locate the first wrong result on a request path

Retain the [boundary trace](../competencies/cmp/trace_behavior.md) for a response mapping defect.
The Lab 07 tally replay ends before encoding.

Proposed exercise.
Follow the [supplied diagram](#worked-example) in both directions.
Identify two adjacent observations that bracket the first wrong value.

### Practise

Check the page, locate the call and inspect values across the return path.

### Required capabilities

Trace one isolated owner request for a closed poll through returned rows, computed counts, encoded body and settled page.
Inspect caller, arguments, branch and result.
Restore the seed and repeat at the same stops with only a response mapping defect.
The body changes while computed counts stay fixed.
Rehearse [the complete trace](../delivery/full-pilot.md#results-trace).
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

### Constraints

Use the [investigation budget](../constraints/con/investigation_time.md) to limit the case to one poll.
