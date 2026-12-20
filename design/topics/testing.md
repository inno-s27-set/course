# Testing and analysis

## Members

- [CONCEPT-007 · Test oracle](../concepts/concept/CONCEPT-007.md)
- [OP-008 · Run a supplied test](../operations/op/OP-008.md)

## Worked example

In [EX-009](../exercises/ex/EX-009.md), start each run with only Ana and Ben on A.
While voting is open Ana changes to B. Close voting and read the tally.
Before running either supplied case, predict which faulty result can pass each [test oracle](../concepts/concept/CONCEPT-007.md).
Run each test on the latest-choice and ignored-change variants, for four runs in all.
Use the appended-vote row as a prediction only.

| Implementation | Final (A, B) | A + B equals 2 | (A, B) equals (1, 1) |
| --- | --- | --- | --- |
| Latest choice counts | (1, 1) | Pass | Pass |
| Change ignored | (2, 0) | Pass | Fail |
| New vote appended and both counted | (2, 1) | Fail | Fail |

The total stays at two even when the change is ignored. The pair checks both the loss from A and the gain for B.
Keep the actions and initial state identical. Record the revision, selected test, expected value (total or pair) and observed value for each run.
If a test skips or setup fails, record that separately. Neither result shows that the assertion caught the defect.

What if the implementation changes Ben’s vote instead of Ana’s? Both tests pass.
Ask what a [lookup by poll and voter](database.md#worked-example) would need to show. Ana should have B and Ben should have A.
Trying this extension requires [identifiable vote retrieval](../capabilities/cap/CAP-001.md), which the [pilot](../software/sw/SW-001.md) still lacks.

[Week 7](../weeks/WEEK-07/README.md#teaching-links) uses supplied tests in the existing filter and deploy steps.
W7-05 asks whether a single-exercise test can expose a missing filter. Reviewing saved results adds no test run.
[Week 8](../weeks/WEEK-08/README.md) asks what a green workflow establishes. The vote comparison remains proposed.

## Earlier teaching material

[Run a supplied test](../operations/op/OP-008.md).

For the [Lecture Polls project](../course-decisions/cdr/CDR-002.md#teaching-project), check both choice counts after a voter switches from A to B.
A test that checks only the total also passes if the application ignores the change.

> The examples below come from the earlier submission-based labs.

## Practical outcomes

Students explain the purpose and limits of each check (Understand), locate and run provided checks (Apply), and interpret failures and gaps in evidence (Analyze).
Course staff supply the tests and tool configurations.
Distribute the checks across relevant labs.

| Check | Proposed practice in Debugging Gym | Limit to identify |
| --- | --- | --- |
| Unit | Run a counting rule on supplied in-memory records. | The database query may return different records. |
| Integration | Run the repository against a seeded database. | The service may request the wrong exercise. |
| API | Request the count for one exercise and compare the response with the fixture. | The page may render another field. |
| End-to-end | Submit twice and inspect the teacher's count through the browser. | Other workflows remain untested. |
| Regression | Run a supplied duplicate-submission case before and after the patch. | A different counting defect can still pass. |
| Load | Run the [status check](quality.md) under the specified workload. | Higher loads remain untested. |
| Smoke | Check that the deployed version starts and serves a known page. | The submission workflow may still fail. |

Teach these as overlapping descriptions.
One API test can exercise real component integration and guard against a regression.
Illustrate stress and cross-browser testing in lecture only.

## Static and dynamic analysis

Static analysis examines an artifact without executing the program under examination.
Dynamic analysis observes executions, for example by tracing a request or measuring test coverage.
Use the same small change to practice the following checks.

- Run a formatter in check mode and inspect its proposed layout changes.
  Formatting enforces presentation conventions.
- Run a linter and explain an unused variable warning.
  A warning may suggest a missing operation or harmless leftover code.
- Run a static type checker and trace a possible missing value to a function expecting an integer.
  A well-typed integer can still be the wrong count.
- Run the supplied regression test and inspect the actual value at a breakpoint.

For a practical check, ask students to locate and run a named check from the repository and show the result.
For the written quiz, supply a changed diagnostic and ask which claim it supports and which behavior remains unchecked.
A green CI run alone cannot establish individual tool use.

## Coverage demonstration

Assume only the creator may view a private exercise.
The following illustrative implementation has a defect.

```python
def can_view(is_public, is_owner):
    allowed = False
    if is_public:
        allowed = True
    return allowed
```

A passing test for a public exercise executes every executable line in the function.
The false branch remains unvisited.
A supplied test for a private exercise viewed by a non-owner takes that branch and passes.
Both outcomes of the conditional have now been exercised.
A third supplied test for the owner of a private exercise exposes the defect.

Show the three runs in sequence.
Ask which requirement remains unchecked after the second run and why the coverage report cannot answer it.
Distinguish the fraction of executable lines visited from the fraction of possible branch outcomes taken.
Some tools display a combined percentage, so show the individual counts.
See the [coverage.py branch measurement guide](https://coverage.readthedocs.io/en/latest/branch.html).

## Formal verification in lecture

Compare observing specific executions with proving a stated property under explicit assumptions.
For example, a proof that non-owners cannot view private exercises still permits an implementation that denies access to everyone.
The owner access rule needs a separate property.
A proof is only as useful as the properties and assumptions chosen.
Use the [Dafny guide](https://dafny.org/dafny/OnlineTutorial/guide) as instructor background.
No proof writing or verifier setup is proposed.
