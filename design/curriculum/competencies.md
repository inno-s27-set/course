# SET target competencies

By the end of SET, each student should be able to **independently diagnose a fault in a familiar software system and use evidence to justify a choice between candidate repairs**.

## Conditions for independent work

Students know the application and its ordinary behavior from practice.
In the [Lecture Polls pilot](../course-decisions/cdr/CDR-002.md#teaching-project-to-pilot), they first explain why changing a vote moves one count between choices while the total stays the same.
They investigate an unfamiliar problem with access to requirements, documentation, conventional development tools, tests and candidate patches.
Each student chooses what to inspect, predicts what they expect to observe and defends their conclusions without AI assistance or another person supplying those decisions.
The [individual exam](../assessment/exam.md) supplies the patches.
In labs, students [adapt supplied checks](../delivery/independent-work.md#what-students-change) and explain why the evidence matters.

Use the records below to review expected performance and the evidence that would demonstrate it.
The dependencies describe which skills an investigation draws on.
[CDR-003](../course-decisions/cdr/CDR-003.md) explains the choice of targets.
The [Software Project examples](swp-evidence.md) come from 2026 and illustrate where students might use these skills.

## CMP-001

### Reproduce a discrepancy

Given a report of unexpected behavior, the student can show when the system departs from a requirement.

- State the expected result and identify the requirement that supports it.
- Record the starting state, input and observed result so a colleague can reproduce the symptom.
- Find a nearby case that works and explain what changed between the two cases.

**Dependencies** — None within SET.

**Why it matters** — During a customer trial, a teammate needs a repeatable example to investigate a report and a working case to check for regressions.

## CMP-002

### Trace system behavior

Given an input, the student can follow its effects across a relevant boundary in the system.

- Predict which state will change and where the change should be visible.
- Match observations on both sides of the boundary to the same input, such as a request and its database write.
- Explain where observed behavior agrees with or departs from the prediction.

**Dependencies** — None within SET.
Students can practise tracing an ordinary action before investigating a fault.

**Why it matters** — A teammate using an architecture diagram needs to connect the responsibilities shown there to what the running system actually does.

## CMP-003

### Diagnose the cause of a discrepancy

The student can explain how a fault causes the observed symptom and why the evidence favors that explanation.

- Give two plausible causes consistent with the symptom.
- Choose an observation that distinguishes them and predict the result under each explanation.
- Collect the evidence and explain how the fault produces the symptom and why the comparison case works.

**Dependencies** — [Reproduction](#cmp-001) and [tracing](#cmp-002).

**Why it matters** — During maintenance, the same symptom can originate in different components.
A diagnosis helps the team decide where a change belongs.

## CMP-004

### Evaluate competing repairs

The student can judge proposed changes against the requirements and defend a choice using observed results.

- Predict how each patch will behave, including when several patches fix the reported example.
- Find a case that exposes a plausible mistake and test the competing patches separately from the same starting state.
- Justify the choice using the results and verify the original failure and the working comparison case with the chosen patch applied.

**Dependencies** — [Reproduction](#cmp-001) and [diagnosis](#cmp-003) when evaluating repairs for the fault under investigation.

**Why it matters** — A reviewer must be able to spot a change that passes existing tests while violating a requirement on an uncovered case.

## Referencing competencies

Link to the ID heading, for example [CMP-003](#cmp-003).
Assign the next unused number above the highest issued ID.
Keep IDs when renaming or moving competencies and never reuse retired IDs.
