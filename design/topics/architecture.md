# Using architecture to investigate a failure

## Members

- [OP-006 · Check a page after a browser action](../operations/op/OP-006.md)
- [OP-007 · Find a call in source code](../operations/op/OP-007.md)
- [OP-003 · Pause at a breakpoint and inspect a value](../operations/op/OP-003.md)

## Worked example

Use this proposed diagram for [EX-010](../exercises/ex/EX-010.md).
Assume the owner can read results after closure. The pilot specifies student visibility and leaves this teacher view to be verified.
Arrows show calls. Results travel back along the same path. The three middle components share one backend process.

```text
Teacher browser ──HTTP──▶ Handler ──call──▶ Counting service ──call──▶ Repository ──SQL──▶ Database
   render                 encode              tally choices             select rows        store votes
```

Only Ana and Ben voted in poll 17. Both started on A and Ana switched to B before closure.
Predict what crosses each boundary when the teacher refreshes. Follow one isolated request on the same local build with a fixed fixture.
Locate the handler from the requested route and step through its calls.

| Observation on the return path | Expected | Example trace |
| --- | --- | --- |
| Current rows returned to the service | Ana B, Ben A | Ana B, Ben A |
| Service result at the handler | A = 1, B = 1 | A = 1, B = 1 |
| Encoded handler body for poll 17 | A = 1, B = 1 | A = 2, B = 0 |
| Fresh HTTP body and settled page | A = 1, B = 1 | A = 2, B = 0 |

The first disagreement lies between the handler receiving the correct pair and producing its body.
Inspect the response mapping. The trace narrows the search without identifying a particular line.
What if the handler receives A = 2, B = 0 despite correct repository rows?
Follow the service calculation from those rows to its return value.

[Week 7](../weeks/WEEK-07/README.md#teaching-links) shares page inspection, source navigation and debugger practice across topics.
Its submission walkthrough leaves the proposed diagram interpretation unassessed.

## Earlier teaching material

Course staff provide and maintain the diagrams and requirements.
Students use them to investigate a running system.
Independent architecture audits, documentation maintenance and designing a new architecture are outside SET.

## Proposed teaching and assessment for agreed outcomes

Use one question throughout the lesson.
How does a teacher's request for a submission count become a number on screen?
Start with a diagram, follow one real request and zoom into the backend only when the investigation reaches it.
Contrast the layered implementation with a small handler that performs a query directly.
Discuss navigation, testing and the cost of extra indirection.
Leave framework wiring and dependency injection internals outside the lesson.

| Outcome | Revised Bloom level | Lab practice | Individual check |
| --- | --- | --- | --- |
| A. Identify components and explain responsibilities | Understand | Point to the component that displays, computes or stores each value. | Match a responsibility to a component in a written quiz. |
| B. Read an architecture diagram | Understand | Follow a labeled arrow and explain its direction using the legend. | Select the interaction supported by a supplied diagram. |
| C. Explain communication and storage | Understand | Compare a response with stored submission records. | Identify which values cross the API and which persist in the database. |
| D. Locate code by responsibility | Apply | Navigate from the documented route to the handler and counting logic. | Proposed lab spot check — locate the corresponding code for a second route and show it to the TA. |
| E. Trace a request across components | Analyze | Match the exercise ID across browser, service and database observations. | Proposed lab spot check — trace a second request and justify which observations belong together. |
| F. Explain backend responsibilities | Understand | Annotate a supplied call sequence orally using handler, service, repository and domain responsibilities. | Match short excerpts to their roles in this implementation. |
| G. Explain the benefits and costs of separation | Understand | Compare changing the counting rule in two supplied implementations. | Select the supported explanation of what becomes easier to test and what takes more navigation. |

D and E can share one spot check.
Measure TA time before committing to this format.
A quiz about where to look gives limited evidence that a student can navigate a running system.

## H1 as a quiz variant of B and C

Supply a diagram specifying that all submission checks go through the API.
The question explicitly states that a faulty build sends a request from the browser directly to the checker.
Ask which documented interaction rule the trace violates.
Credit recognition of the bypass.
Students need neither audit the repository nor correct the diagram.

## Quiz variant on conflicting requirements

The following rules are illustrative and local to this question.

- R1 — Only the creator can view the contents of a private exercise while it remains private.
- Proposed R2 — A teacher can view every exercise created by an enrolled student, including exercises that remain private.

A student creates a private exercise.
Their teacher did not create it.
Can R2 be added while keeping R1 unchanged?

1. Yes, because the teacher is authenticated.
2. Yes, because the newer proposal automatically supersedes R1.
3. No, because R1 denies and R2 grants access to the same teacher for the same exercise.
4. No, because accepted requirements can never change.

Credit option 3.
A team could negotiate a revision to R1 before accepting R2.
The item assesses recognition of a contradiction under given rules.
It leaves the policy decision to stakeholders.
