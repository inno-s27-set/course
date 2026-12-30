# What still needs checking?

Start with the [Lecture Polls decision](course-decisions/cdr/evaluate-lecture-polls.md).
We chose the application for developing examples.
Whether first-year students can follow a vote through it remains open.

Use **pilot** for a rehearsal of a whole activity with representative students under the intended conditions.
The **exam pilot** covers the supervised investigation, submission and live defense.
For a narrower question, name the action and who can answer it.
A staff walkthrough can expose a shortcut in a task.
Only observing students can tell us whether they recognize it or how long they need.

## Check preparation before use

Run the [coverage tests and both report checks](helpers/README.md#review-preparation-before-use).
Review [preparation gaps](views/preparation.md) against the cited evidence and check the [revision tables](../students/revision.md) against quiz scope.
Passing the checks establishes that the pages are current.
It does not establish student mastery.

## Before involving students

- **Check the example.**
  Run the [changed vote](https://github.com/inno-s27-set/lecture-polls/blob/c9abcabf742fa22be09de17c868f60945cea159d/docs/quality-requirements/QR-001.md) on a working build.
  Verify that both choice counts, the request and the stored choice agree.
  Review the [full pilot assessment](delivery/full-pilot.md) for missing observations and unverified environment checks.
  Fix missing or misleading evidence before interpreting a student’s difficulty tracing it.
- **Test the environment.**
  On the intended VM, measure [startup and reset](delivery/lab-lifecycle.md), repeat a failed deployment and run the checker.
  Test [submission retrieval](assessment/exam.md#proposed-report-in-the-assigned-repository) after a later push.
  Resolve failures before timing work that depends on these operations.
- **Walk through the exam.**
  Give staff [the report and repairs in advance](assumptions/asm/undisclosed-help.md).
  With working source and all diffs available, try to pass by replaying the example or reciting a reversal.
  Revise the incident or changed case if either shortcut satisfies the [criteria](assessment/grading.md) without an explanation.
- **Estimate staffing.**
  Check [timetable overlaps](assumptions/asm/group-schedule.md) and compare lab visit schedules using simulated queues.
  Use the estimates to choose a schedule to try, then measure actual waits, missed visits and delayed help in a representative lab.

## Questions for students

| Question                                            | What to observe                                                                                                                                                                                             | What the result changes                                                                                             |
| --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Can beginners work with the tools?                  | During [setup](assumptions/asm/prior-tool-experience.md), ask students to edit an input, rerun a test and explain a failure. Record help needed.                                                            | Adjust instruction before the first independent task.                                                               |
| Can students follow the voting rule?                | After HTTP and SQL practice, ask for a prediction and an [unaided trace](course-decisions/cdr/evaluate-lecture-polls.md#revisit-when) of a normal vote change. Record the first point where help is needed. | If the prediction is right but the trace breaks down, simplify the path and retry before choosing an exam incident. |
| Does a lab fit?                                     | [Time a fresh investigation](delivery/independent-work.md#timed-exercise) including setup, retries, verification and reporting. Compare the full set of activities with 100 minutes in labs 2–9.            | Shorten or defer work that crowds out interpretation or verification. Retest the revised case.                      |
| Do quizzes distinguish understanding from guessing? | Review [quiz responses](assessment/assessment.md) for difficulty and plausible guesses. Time staff entry and verification separately with 25 papers.                                                        | Revise weak questions and adjust the marking workload.                                                              |

## Exam pilot and grading

1. **Time lab 10.**
   Check whether students can investigate, compare repairs, verify and submit within [165 minutes](assessment/exam.md#defense-capacity).
   In the [supervised investigation](<../backlog/tasks/task-95 - Pilot-the-supervised-lab-10-investigation.md>) (TASK-95), allow prior knowledge.
   Check for competing predictions, matched evidence, a working comparison and an observation that would contradict the explanation.
   Record interruptions and missed receipts.
   Test early defenses separately and drop them if supervision suffers.
2. **Time lab 11.**
   Check whether one TA can hear [25 defenses in 180 minutes](assessment/exam.md#lab-11-timing-sheet), including transitions and scoring.
   If reasoning gets cut short, simplify setup or add capacity.
3. **Compare judgments.**
   Have two TAs independently [score the same work](assessment/grading.md#pilot-before-setting-policy), including borderline attempts.
   In [marking calibration](<../backlog/tasks/task-98 - Calibrate-individual-judgments-and-marking-workload.md>) (TASK-98), include [both reversals](assessment/grading.md#worked-example--reversing-the-fault).
   Flag [unsupported credit](risks/risk/revealing-repairs.md) if replay or a supplied choice substitutes for reasoned predictions for both repairs and an independently chosen and interpreted check on a changed case.
   Resolve disagreements about hints and minimums and repeat on fresh work.
   Rehearse [reassessment](assessment/grading.md#targeted-reassessment) with equivalent cases.
   The borderline cases, rehearsal timing sheets and calibration procedure are kept in the instructor `assessment` submodule.
4. **Confirm policy separately.**
   Ask the university which grading, reassessment, appeals and retention rules apply before adopting minimums or carrying evidence forward.

Record observations against the relevant [assumption](assumptions/README.md) or linked procedure, including who took part, conditions, help given and what changed.
Keep estimates separate from observations.
The [TA workload study](studies/ta-workload/README.md) models hypothetical queues for the current plans.
Its timings cannot establish feasibility for Lecture Polls.
