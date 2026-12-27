# Testing and analysis

Student reading and examples in [Checking results and measuring time](../../wiki/testing.md).
Worked investigation in [A fast download with the wrong file](../../wiki/examples/wrong-file.md).

## Worked example

In [the assertion comparison](#proposal--compare-two-checks-for-an-ignored-change), start each run with only Ana and Ben on A.
While voting is open Ana changes to B.
Close voting and read the tally.
Before running either supplied case, predict which faulty result can pass each [test oracle](../../wiki/testing.md#test-oracle).
Run each test on the latest-choice and ignored-change variants, for four runs in all.
Use the appended-vote row as a prediction only.

| Implementation                     | Final (A, B) | A + B equals 2 | (A, B) equals (1, 1) |
| ---------------------------------- | ------------ | -------------- | -------------------- |
| Latest choice counts               | (1, 1)       | Pass           | Pass                 |
| Change ignored                     | (2, 0)       | Pass           | Fail                 |
| New vote appended and both counted | (2, 1)       | Fail           | Fail                 |

The total stays at two even when the change is ignored.
The pair checks both the loss from A and the gain for B.
Keep the actions and initial state identical.
Record the revision, selected test, expected value (total or pair) and observed value for each run.
If a test skips or setup fails, record that separately.
Neither result shows that the assertion caught the defect.

What if the implementation changes Ben’s vote instead of Ana’s?
Both tests pass.
Ask what a [lookup by poll and voter](database.md#worked-example) would need to show.
Ana should have B and Ben should have A.
Trying this extension requires [identifiable vote retrieval](plan/PLAN-07/brief.md#exlab-07ex-02), which the [pilot](../delivery/full-pilot.md) still lacks.

[Week 7](plan/PLAN-07/README.md#teaching-links) uses a local comparison of two tally functions.
[The Week 7 candidate comparison](plan/PLAN-07/README.md#assessment-coverage) asks which pair exposes an incorrect even split and why checking only the total misses it.
[Week 8](plan/PLAN-08/README.md) asks what a green workflow establishes.
Use the [public practice repairs](../assessment/grading.md#lecture-polls-practice-example) in the 70-minute investigation.
Budget 40 minutes for the assertion, browser replay and workflow check and 30 for a local comparison.
Give students the two patches without the answer table.
Have them predict a case that separates the patches before running each from the same clean starting revision.
Keep Ben on A and reset before each sequence.
Verify the selected repair on the reported switch and a no-switch control.
If time runs short, supply the browser trace and CI reports and retain the independent comparison.

## Teaching notes

For the [Lecture Polls project](../course-decisions/cdr/evaluate-lecture-polls.md#teaching-project), check both choice counts after a voter switches from A to B.
A test that checks only the total also passes if the application ignores the change.

## Practical outcomes

Students explain the purpose and limits of each check (Understand), locate and run provided checks (Apply), and interpret failures and gaps in evidence (Analyze).
Course staff supply the tests and tool configurations.
Distribute the checks across relevant labs.

| Check       | Proposed practice in Lecture Polls                                        | Limit to identify                                |
| ----------- | ------------------------------------------------------------------------- | ------------------------------------------------ |
| Unit        | Run a counting rule on supplied in-memory records.                        | The database query may return different records. |
| Integration | Run the repository against a seeded database.                             | The service may request the wrong poll.          |
| API         | Request the count for one poll and compare the response with the fixture. | The page may render another field.               |
| End-to-end  | Change a vote, close voting and inspect both counts through the browser.  | Other workflows remain untested.                 |
| Regression  | Run a supplied changed-vote case before and after the patch.              | A different counting defect can still pass.      |
| Load        | Run the [results check](quality.md) under the specified workload.         | Higher loads remain untested.                    |
| Smoke       | Check that the deployed version starts and serves a known page.           | The voting workflow may still fail.              |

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

Assume a voter may change a choice only while voting is open and the requested choice belongs to the poll.
This faulty implementation ignores the second condition.

```python
def can_vote(is_open, valid_choice):
    allowed = False
    if is_open:
        allowed = True
    return allowed
```

A valid choice in an open poll exercises every executable line.
A valid choice in a closed poll also tests the false branch and is correctly rejected.
An invalid choice in an open poll exposes the defect despite full branch coverage.

Show the three runs in sequence.
Ask which requirement remains unchecked after the second run and why the coverage report cannot answer it.
Distinguish the fraction of executable lines visited from the fraction of possible branch outcomes taken.
Some tools display a combined percentage, so show the individual counts.
See the [coverage.py branch measurement guide](https://coverage.readthedocs.io/en/latest/branch.html).

## Formal verification in lecture

Compare observing specific executions with proving a stated property under explicit assumptions.
For example, a proof that non-owners cannot close polls still permits an implementation that denies access to everyone.
The owner access rule needs a separate property.
A proof is only as useful as the properties and assumptions chosen.
Use the [Dafny guide](https://dafny.org/dafny/OnlineTutorial/guide) as instructor background.
No proof writing or verifier setup is proposed.

## Proposal — Compare two checks for an ignored change

Retain the four-run [assertion comparison](../competencies/cmp/evaluate-check.md) for Week 8 review.
It leaves workflow and browser coverage open.

Proposed exercise.
Predict and demonstrate which supplied checks detect an ignored switch.
Explain a remaining blind spot.

### Practise

Run the supplied tests on both correct and faulty variants and compare their [oracles](../../wiki/testing.md#test-oracle).

### Required capabilities

Reset two voters between runs.
Run total and per-choice assertions separately on correct and ignored-switch implementations.
Report expected and actual values for all four combinations and distinguish failure from skipped execution.
Check [local test execution](../delivery/full-pilot.md#test-execution).
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.
