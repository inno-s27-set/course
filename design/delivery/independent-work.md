# Independent work in SET labs and exams

[CON:ai-assistance](../constraints/con/ai-assistance.md) prohibits AI assistance throughout labs and exams.
Disable AI completion and chat in editors and other tools.
Do not use AI to generate, explain or review code, interpret output or draft answers.
A claim printed in a staff exercise is material to evaluate.

## References, tools and human help

During computer work, students may look up course examples and syntax, use ordinary symbol completion, step through code in a debugger, run tests and queries, and use supplied workload runners and automated checks.
Students choose which observation to collect and explain what it means.

| Setting                                                             | References and tools                                                            | Human help                                                                                                                                                                                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Practice in labs 1–9                                                | Lab guide, wiki, troubleshooting steps and conventional tools                   | Partners may discuss observations and review changes. Students may ask TAs for help and use [hints or a complete repair sequence](reference.md#help-at-the-point-of-failure) without penalty.                                      |
| Individual practical check                                          | Keep the lab references and tools available.                                    | Each student demonstrates the operation. The TA may give hints and must [record a guided demonstration](../assessment/assessment.md#exercise-checkpoints) as guided. A partner cannot demonstrate for them.                        |
| Paper quizzes                                                       | Closed book, no electronic devices                                              | Answer individually.                                                                                                                                                                                                               |
| [Exam investigation and live defense](../assessment/exam.md#lab-10) | Supplied requirements, course references, tests, patches and conventional tools | Work individually. No peer help or sharing exam work. Staff may clarify instructions. In the defense, [record any hints](../assessment/grading.md#mark-the-live-defense) and credit only decisions the student made independently. |

## Conditions for independent work

Students know the application and its ordinary behavior from practice.

> **Example — Lecture Polls.**
> Students first explain why [changing a vote](../course-decisions/cdr/evaluate-lecture-polls.md#teaching-project) moves one count between choices while the total stays the same.

In labs and the [individual exam](../assessment/exam.md), students can read the [working implementation, fault changes and every repair](../course-decisions/cdr/release-changes-together.md) at any time.
They may already know the cause.
They can use requirements, documentation, conventional development tools and tests.
For independent work, students choose what to inspect, predict results and defend their conclusions without AI assistance or another person supplying those decisions.

Record which choices the materials or a hint supplied.
A student who follows a supplied trace can still match observations for one input and explain their significance.
To assess independent selection, observe the student choose where to look on a changed case.
A supervised demonstration supports a claim about the decisions observed then.
It cannot establish unaided discovery, authorship of earlier work or absence of rehearsal.

In labs, students [adapt supplied checks](#what-students-change) and explain why the evidence matters.

## What students change

Staff provide the starting state, reset and run commands, a working example, a short syntax reference and a scenario with measurable acceptance criteria.
Students can complete the work by hand, including selecting and running existing automation.
They need neither to elicit requirements nor to write a script from scratch.

Use these examples to review a proposed lab.
The data, names and thresholds are illustrative.
Give students the starting examples and keep the sample choices below for the instructor walkthrough.

### Python test

Staff supply a function that counts votes and a passing test for two voters.
Votes arrive in order, and only the last choice per voter counts.
Every choice count must match exactly, including zero.

```python
votes = [("Ana", "A"), ("Ben", "B")]
actual = count_votes(votes)
assert actual == {"A": 1, "B": 1}, actual
```

Show how to copy a parenthesized pair inside the list, separate entries with commas and edit the expected dictionary.
Explain that `==` compares the complete result and a failed `assert` stops the test and displays the value after the comma.
A student might append `("Ana", "B")` and predict `{"A": 0, "B": 2}`.
Run the edited test and inspect the actual counts.
Checking only that the votes add up to two would miss a bug that counts Ana’s first vote.

### SQL query

Staff supply a table of current choices with one row per voter per poll and a fixture in poll 7 where Ana switches from A to B and Ben votes for B.
The stored choice must equal the last accepted choice for each voter.
Start with a working lookup for Ben.

```sql
SELECT choice FROM votes WHERE poll_id = 7 AND voter = 'Ben';
```

Mark the numeric poll ID and single-quoted voter name on the reference.
Explain that both filters must match.
A student might keep poll 7 and substitute `'Ana'` to check the changed vote.
If the row says B while the display still counts Ana under A, inspect how the stored votes become the displayed result.

### Workload configuration

Staff supply a runner that resets an empty poll, submits one vote per distinct voter and reports latency and the final vote counts.
For this exercise, at both 10 and 20 concurrent voters, every vote must count and at least 95 of 100 requests must finish within 500 ms.

```toml
voters = 100
concurrency = 10
```

Explain that the first number sets the total and the second limits simultaneous requests.
Show where to edit unquoted integers and how to reload the file.
A student might change only `concurrency` to `20` and compare the two run summaries.
Even 99 timely responses fail to establish acceptance if the results show only 98 votes.

## Timed exercise

Recruit first-year students with little independent Python practice.
Check [entry skills](../assumptions/asm/prior-tool-experience.md) by observing a first run and a small input edit.
After the planned instruction, give each student a fresh case, the supplied references and tools, with AI disabled.
Have them work alone so a partner cannot hide a missing step.

Time setup and reset, reading and prediction, syntax lookup and edits, execution and debugging, then verification and recording evidence.
Include retries and submission where required.
For each student, log elapsed time, unfinished steps and every intervention.
If someone needs a hint, record where unaided progress stopped and time the assisted remainder separately.

Compare the full investigation with the [100 minutes available in each of labs 2–9](../constraints/con/investigation-time.md).
Review slow and incomplete attempts alongside typical times.
If syntax or setup crowds out interpretation, supply the missing example or simplify the fixture and repeat with a fresh case.
Keep the choice of evidence with the student.
Check the [exam schedule](../constraints/con/exam-timetable.md) separately.

## Support by competency

These examples show what staff can supply when designing a task.
Apply the [rules for the setting](#references-tools-and-human-help) and record any decisions a hint supplies.

### [Communicate evidence for a decision](../competencies/cmp/communicate-evidence.md)

Staff supply a short report template, scenario and run results.

### [Determine which requirement applies](../competencies/cmp/determine-requirement.md)

Staff supply a release label, dated rules, their status and an example action.

### [Judge whether a check can detect a violation](../competencies/cmp/evaluate-check.md)

Staff supply runnable examples, sample outputs and editing instructions.
The student independently chooses the counterexample and the revision, then explains the before and after results.

### [Explain how code transforms an input](../competencies/cmp/explain-transformation.md)

Staff supply a short Python function, a runnable example and a reference for loops and dictionaries.

### [Inspect stored state for a specific case](../competencies/cmp/inspect-stored-state.md)

Staff supply a seeded database, schema, read-only access and a working lookup for another case.

### [Interpret a CI run](../competencies/cmp/interpret-ci-run.md)

Staff supply a workflow diagram, revision and two short run logs.

### [Judge compliance with supplied quality criteria](../competencies/cmp/judge-compliance.md)

Staff supply reset instructions, a working check and a syntax reference.
The student independently selects the observations and explains how they support each verdict.

### [Localize a service reachability failure](../competencies/cmp/localize-reachability-failure.md)

Staff supply a host diagram, port mapping, working probe examples and guided VM access.

### [Locate code by responsibility](../competencies/cmp/locate-code.md)

Staff supply a component map, route list, searchable source and a worked route.

### [Prepare a focused change for review](../competencies/cmp/prepare-change.md)

Staff supply a prepared branch, patch, task description and Git reference.

### [Prevent credential disclosure](../competencies/cmp/prevent-credential-disclosure.md)

Staff supply synthetic credentials, an audience description and a reporting procedure.

### [Reconcile a metric with its source records](../competencies/cmp/reconcile-metric.md)

Staff supply a dashboard snapshot, a small event list, field definitions and a time window.

### [Recover one service without losing state](../competencies/cmp/recover-service.md)

Staff supply a disposable stack, service map, prepared probes, read-only lookup and restart instructions.

### [Run a known revision](../competencies/cmp/run-known-revision.md)

Staff supply a prepared environment, revision identifier, run and reset instructions and a shell reference.

### [Verify an access rule](../competencies/cmp/verify-access-rule.md)

Staff supply an ownership rule, two teacher sessions, a working close request and reset instructions.

### [Verify a deployed revision](../competencies/cmp/verify-deployment.md)

Staff supply the review and CI records, staging URL, build lookup and guided deployment steps.
