# Assessment and passing criteria

Use the [individual investigation and live defense](exam.md) and [TA grading guide](grading.md) for the exam pilot.

## Grading baseline for the individual exam

Use the [earlier weights](#working-grading-model) of 30% labs, 40% quizzes and 30% exam as a reference during the exam pilot.
The weights remain provisional for the new exam.
[Moodle](../constraints.md#con-014) holds the official grades.
Resolve submission recovery and reassessment procedures and confirm institutional grading, appeals, recording and retention rules before publishing requirements.

## Working grading model

For planning, compute each component as a percentage and calculate 0.30 × labs + 0.40 × quizzes + 0.30 × individual exam.
Check the [component and overall requirements](#passing-criteria) separately.
Trial the [three exam minimums](grading.md#proposed-minimums) separately from the numerical grade.
Passing labs requires participation in both [individual practical checks](#formative-practical-checks).
Performance during the checks is ungraded.
Confirm whether the university records SET as pass/fail or awards a grade.
Verify the overall pass mark and university reassessment rules before publication.

## Assessment systems

The custom web interface handles automated lab checks, attempt history, diagnostics, paper quiz entry, scoring and feedback.
Course staff export lab scores, quiz scores and both practical check statuses to Moodle so the gradebook remains usable after the assessment service closes.
Moodle holds the official gradebook, overall course grades, announcements and deadlines.
GitHub hosts course materials, the wiki and lab repositories.
Test [exam submission and retrieval](exam.md#proposed-report-in-the-assigned-repository) before confirming the workflow and results schedule.

Include a [group roster for formative checks](#spot-check-roster) in the lab section of the web interface.
Leave the overall course dashboard to Moodle.
Preserve the link between each quiz item and its learning outcome for later analysis.

### Moodle grade export

Each week, include both practical check statuses in the Moodle export alongside the available lab and quiz scores.
Keep all 18 regular lab and quiz marks in Moodle.
Add two zero-weight items visible to each student in their own gradebook.

| Moodle item                 | Value from the TA roster                  |
| --------------------------- | ----------------------------------------- |
| Practical check · Weeks 2–5 | Pending or Complete for the first period  |
| Practical check · Weeks 6–9 | Pending or Complete for the second period |

Export **Complete** for both guided and independent demonstrations.
Keep the level of help, observations and follow-up notes private.
After a make-up or reassessment, update the item for the original period.
Verify both items are complete before confirming a lab pass, even when the weighted score is 30/30.
Neither item changes the numerical grade.

- **Labs 1–9** — Import each best complete attempt out of 100, including technical and report points.
  Apply the [lab weights](#lab-weights) to obtain the contribution out of 30.
- **Quizzes 1–9** — Import every score out of five, including the dropped score.
  Use the [best eight](#quiz-weights) for the contribution out of 40.
  Preserve the distinction between absence, a graded zero and results awaiting entry.

For [quiz reassessment after an overall shortfall](#extra-quiz-for-an-overall-shortfall), record the extra score separately and retain all nine original marks.
For [reassessment below the quiz minimum](#reassessment-below-the-quiz-minimum), record the cumulative test score out of 20 separately and retain all nine original marks.
Use the higher of the original best-eight total and the scaled cumulative test score, both out of 40.
If an extra quiz follows a passing cumulative test, apply the one-point rule to the quiz contribution once and keep both raw scores unchanged.
Use component totals for reconciliation and avoid counting them again as graded items.

> **Example.**
> 24 lab points, 32 quiz points and 80% on the exam give 24 + 32 + 24 = 80/100 under the working weights.

Apply the [passing criteria](#passing-criteria) separately.

### Evidence to retain after shutdown

Give each student a short explanation with each grade in Moodle.

> **Example.**
> “Lab 4 — 90/100.
> Attempt 3 earned 80/90 for technical checks and 10/10 for the report.
> The external request timed out (0/10).”

For quizzes, include the variant, recorded responses and missed question numbers after all groups finish.
Keep the evidence accessible without links to the retired service.

Retain a staff-only archive in approved university storage, keyed by student ID, assessment and attempt.
Use readable files with a guide to the fields and scoring rules.

> **Example.**
> Store grades in CSV files and detailed check results in JSON files.

- **Every lab attempt** — Record the attempt ID, receipt time, eligibility, completion status, submitted and deployed revisions, checker version and all available results.
  Include per-check points, expected and observed results, report checks and reasons for blocked or interrupted runs.
  Retain each version of the checker and scoring rules once for the course.
- **Highest-scoring eligible complete attempt per lab** — Record which attempt supplied the Moodle grade and archive the submitted files for that attempt only.
  Include the source, configuration, report and referenced attachments at the submitted commit.
  Capture the files when an attempt becomes the best so later changes to the fork cannot erase the evidence.
  Exclude credentials and unrelated logs.
- **Practical checks** — Preserve each student’s completion status for each period so staff can reconstruct the lab pass decision.
- **Quizzes** — Preserve the marked papers or approved scans, variant questions and keys, entered responses, absence records and any corrections.
  Record which scores were dropped before and after any reassessment.
- **Exam pilot** — Preserve the submitted report, applied repair, revision and receipt time under approved retention rules.
  Keep [defense observations](grading.md#mark-the-live-defense) separate from the submitted evidence.
  Document the judgment and explain any shortfall in writing.
- **Corrections** — Record the previous and revised marks, reason, date and responsible staff member.

Before shutdown, reconcile both practical check statuses, every imported grade and each component total against the final export.
Verify that each lab grade points to a complete set of files for the selected attempt.
Have a second instructor use only Moodle and the archive to reconstruct the best score from the attempt history, explain a disputed check and recalculate a quiz score.
Confirm the archive owner, staff access and institutional retention period before deleting service data.
[Moodle grade import](https://docs.moodle.org/en/Grade_import) supports CSV.
[Moodle grade history](https://docs.moodle.org/en/Grade_history) can be disabled or time-limited.

## Evidence for each component

- **Labs (30%)** — Allocate 90% of each graded lab to technical results and 10% to report completeness.
  Students can use [troubleshooting advice, hints or the complete repair sequence](../delivery/reference.md#help-at-the-point-of-failure) without penalty.
  Every lab requires a [short report](#required-lab-reports) checked automatically for completeness.
  Report quality and oral explanations carry no separate points.
  A passing check establishes the result under the tested conditions.
- **Quizzes (40%)** — Assess individual conceptual reasoning with changed inputs, observations or constraints.
- **Exam (provisional 30%)** — Assess [investigation, explanation, patch comparison and verification](grading.md#mark-the-submitted-work), then assess independent reasoning on a changed case using tools the student chooses.

> **Example — Debugging Gym, week 7 pilot.**
> A submission records one student’s attempt at an exercise.
> The week 7 lab can check that three submissions from two students count as two students and that another exercise is unaffected.
> The week 8 quiz can show a different dataset and ask which counting error a passing test would miss.

### Individual evidence in the exam pilot

Use the [target competencies](../competencies/README.md) to prepare practice and quiz variants.
Each student supplies the evidence in the last column.
Lab results and selected quiz answers cannot replace it.

| Target                                    | Example lab practice (Lecture Polls) | Possible quiz item                      | Required individual evidence                                                                                    |
| ----------------------------------------- | ------------------------------------ | --------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| [CMP-001](../competencies/cmp/CMP-001.md) | Replay a changed vote                | Which nearby case works?                | Report the starting state, failure and working comparison against the rule.                                     |
| [CMP-002](../competencies/cmp/CMP-002.md) | Follow a vote into storage           | Which row matches the request?          | Match both sides of one relevant boundary in the report.                                                        |
| [CMP-003](../competencies/cmp/CMP-003.md) | Contrast lost writes and stale reads | Which observation separates them?       | Report competing predictions, evidence and the mechanism behind both cases.                                     |
| [CMP-004](../competencies/cmp/CMP-004.md) | Compare repairs after a reset        | Which patch violates a requirement?     | Test competing repairs, justify the choice and submit the verified repair. Predict both live on a changed case. |
| [CMP-005](../competencies/cmp/CMP-005.md) | Check counts and response time       | What remains unknown from timing alone? | Report expected and observed values, verdicts and limits for supplied criteria.                                 |
| [CMP-006](../competencies/cmp/CMP-006.md) | Strengthen a total-only test         | Which wrong result passes?              | Show a missed violation and run an adapted check on wrong and compliant results.                                |

In the [defense](exam.md#individual-defense), every student independently chooses and interprets a check.
Sample one trace and one changed condition per student.
Rotate boundaries, quality scenarios and test gaps across variants.
Practise rejecting all repairs, leaving compliant systems unchanged and weighing tradeoffs between acceptable repairs in labs and quizzes.
The repair exam samples an incident with at least one qualifying patch.
It cannot establish mastery of every scenario or tool.
Keep [formative debugger participation](../competencies/README.md#supporting-operations-in-the-exam) separate from exam proficiency and the current two-check roster.

## Lab weights

The table gives the maximum contribution in percentage points of the course grade.

| Lab              | Technical results | Report completeness | Total |
| ---------------- | ----------------: | ------------------: | ----: |
| Lab 1            |               1.8 |                 0.2 |     2 |
| Each of labs 2–9 |              3.15 |                0.35 |   3.5 |
| All nine labs    |                27 |                   3 |    30 |

Multiply each lab’s best complete score out of 100 by its course weight and divide by 100.
Add the nine contributions to get the lab contribution out of 30.
For the lab component percentage, divide that total by 30 and multiply by 100.
Students need at least 24 of the 30 course points and [both practical checks](#frequency) to pass labs.
There is no minimum score for any individual lab.

## Quiz weights

Give nine quizzes at the start of sessions 2–10.
Students take the closed-book quizzes on paper without electronic devices.
Print all commands, diagrams, logs and other evidence needed to answer the questions.
The TA collects the papers before students open their laptops for lab work.
Each quiz lasts 15 minutes and contains five questions worth one point each.
Give four options per question, with exactly one correct answer.
Students select one option.
Provide instructors with the answer, its rationale and the misconception behind each distractor.
Budget an average of three minutes per question, including time to read any supplied evidence.
The first quiz in session 2 covers week 1 exclusively.
In sessions 3–10, use four questions on the previous week's lecture and lab and one on any earlier week.

> **Example.**
> Session 8 can combine four questions on week 7 database work with one on week 3 container persistence.

Identify the source week and outcome of each question in the instructor key.

Drop the lowest quiz score and add the remaining eight scores out of five.
Each retained point contributes one percentage point to the course grade.
Divide the total by 40 and multiply by 100 to get the quiz component percentage.
The 50% quiz minimum corresponds to 20 of the 40 retained points.

Enter a missed quiz as zero for this calculation.
One absence can therefore be absorbed by the dropped score.
With two missed quizzes, one zero still counts.

> **Example.**
> Seven perfect scores and two absences yield 87.5% for quizzes and 35 of the 40 course points.

## Marking paper quizzes

Each student writes their identifier on the sheet bearing the printed variant code.
After class, the TA selects the quiz and student in the web interface, confirms the printed variant code and enters all five responses in order.
The interface compares the responses with that variant’s key and awards one point per correct answer.
Store the responses and variant alongside the score out of five.

> **Example.**
> The response `ACBDA` against the key `ACBCA` earns 4/5.

Keep each response in its original position, including blanks.
Distinguish a missed quiz from a paper awaiting entry.
Keep the paper available to resolve disputed entries.
If an answer key is corrected, rescore all affected papers and recalculate each student's best eight.
Time entry and verification with 25 papers to estimate staff time.

### Releasing quiz feedback

Wait until all groups have completed the quiz before publishing answers and explanations.
For each variant used, identify the variant code and question number, give the correct answer and explain the reasoning.
Include enough of the scenario for students to review it without their paper.
Keep unused questions and future variants private.

### Student quiz results

Show each student their quiz scores out of five and current aggregate in the web interface.
Label the aggregate provisional while results are outstanding.
Show which scores count and which score was dropped.
Distinguish a missed quiz from a paper awaiting entry.

After all groups finish, show each question from the student's variant alongside their recorded response, the correct answer and the explanation.

### Later enhancement — revision by learning outcome

Group released questions by learning outcome and link missed items to the relevant wiki sections and practice questions.

Show the evidence behind each revision suggestion.

> **Example.**
> “Container persistence — 1 of 2 correct” links to both questions and highlights the missed one.

For a single question, show the result with a limited-evidence note.
Avoid inferring practical proficiency from a quiz answer.

For revision, include answered questions from a dropped quiz and label their source.
Absences supply no evidence about individual outcomes.
The breakdown does not change the best-eight grade.

## Equivalent quiz variants

Distribute several equivalent paper variants across the ten groups.
Plan one variant per distinct quiz time slot.
Groups starting simultaneously use the same paper and key.
Give each later slot a fresh variant, even when only one group attends.

> **Example.**
> Ten groups across four start times need four variants per quiz.

Print a variant code on each paper and its corresponding answer key.

Plan the same five question slots across all variants.
For each slot, keep the source week, learning outcome, reasoning task and point value fixed.
Vary the inputs, configuration or observations so students must interpret their own evidence.
For the review slot, draw on the same earlier outcome across all groups.

Before printing, have a second instructor solve the variants and compare reading time, reasoning steps and plausible distractors.
Check that exactly one answer follows from the evidence in each version.
After marking, compare responses by question and variant.
Investigate large differences for ambiguous wording or uneven difficulty, taking group differences into account.

## Quiz preparation

For each quiz, give students observable learning outcomes, links to the relevant wiki sections and representative questions with explanations.
Use the same four-option format and depth as the graded quiz.
Reserve the graded question bank for assessment and vary the evidence students interpret.
Keep the preparation set within the planned 30 minutes, including review of earlier material.

### Practice example for session 8

In Debugging Gym, each submission records one student’s attempt at an exercise.

**Outcome** — Predict how filtering and counting distinct students affect an exercise total.
Review [counting students and submissions](../delivery/reference.md#counting-students-and-submissions).

The teacher wants the number of different students who submitted to exercise X.
The database contains these four submissions.

| Exercise | Student |
| -------- | ------- |
| X        | Ada     |
| X        | Ada     |
| X        | Ben     |
| Y        | Chen    |

Which calculation meets the requirement even if more submissions arrive?

1. Count every row in the table.
2. Count every row for X.
3. Count distinct student IDs across the whole table.
4. Keep only rows for X and count distinct student IDs.

<details>
<summary>Check your reasoning</summary>

Option 4 gives two students, Ada and Ben.
Option 1 counts all four attempts.
Option 2 excludes Y but counts Ada twice.
Option 3 counts Ada once but includes Chen, who submitted only to Y.

</details>

## Submission schedule

Under the Friday and Saturday timetable, both groups of students share the same deadline for each of labs 1–9.
Submit the lab, including its report, by 23:59 on the Thursday following the lab.
Lab 9 is due on the Thursday before session 10, subject to [outage extensions](#submission-outages).
Session 10 opens with the last quiz, leaving 165 minutes for the [supervised investigation](exam.md#lab-10).
Submit the report and applied repair before leaving, by the end of that session.
The submitted work stays frozen for the [individual defense](exam.md#individual-defense).
Students who pass an early voluntary defense in session 10 are excused from session 11.
Schedule everyone else in session 11.
No regular coursework is due after the final session.

## Passing criteria

| Component            | Minimum                                                                                     | Status                                                                                  |
| -------------------- | ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Labs                 | 80% of the weighted lab component (24/30) and both [practical checks](#frequency) completed | Agreed.                                                                                 |
| Quizzes              | 50% across the best eight quizzes (20/40)                                                   | Agreed.                                                                                 |
| Individual exam      | Investigation, evaluation and independence must each be demonstrated in the exam pilot      | [Compare TA judgments](grading.md#pilot-before-setting-policy) before setting minimums. |
| Overall course score | 60/100 in addition to all component minimums                                                | Provisional pending university confirmation.                                            |

> **Example.**
> Under the working weights, 24 lab points, 20 quiz points and 15 weighted exam points total 59/100.
> That falls one point short of the proposed overall mark, regardless of component requirements.

Check unrounded scores against the floors.
Avoid separate pass hurdles for each quiz.
Inspect quiz difficulty and the effect of guessing using responses to a practice quiz.

## Reassessment for an overall shortfall

Subject to university rules, students who meet every component minimum but fall short of the overall pass mark may choose one component for reassessment.
This includes students who first meet all component minimums after reassessment.
Recalculate the course total using the updated marks and allow time for the overall shortfall procedure in the same reassessment round.

The proposal allows a choice of labs, quizzes or the individual exam, subject to confirmation of exam reassessment rules.
Keep the current passing component score unless the reassessment earns a higher score and meets every minimum for that component.
Keep the other two component scores and apply the same weights and passing criteria.

> **Example.**
> Raising the quiz contribution from 20 to 21 would bring the 59-point example above to 60.

Rehearse [targeted reassessment](grading.md#pilot-before-setting-policy) before deciding which exam evidence can carry over or how students may improve a passing result.

### Lab resubmissions for an overall shortfall

Students who choose labs under this rule may resubmit up to two labs of their choice.
Use the original checks and [lab weights](#lab-weights).
For each selected lab, retain the highest score from a single eligible complete attempt across the original submissions and reassessment.
Keep all other lab marks unchanged and recalculate the weighted total out of 30.

> **Example.**
> Raising two regular labs from 80% to 100% adds 0.7 course points each, bringing a course score of 59 to 60.4.

The two-lab limit does not apply to [students below the lab minimum](#reassessment-below-the-lab-minimum).

### Extra quiz for an overall shortfall

Students who choose quizzes under this rule take one additional 15-minute, closed-book paper quiz covering the whole course.
Use five one-point questions with four options and one correct answer each.
For students who passed through the regular quizzes, add the best eight of the ten scores to obtain the revised contribution out of 40.

> **Example.**
> If the lowest of the eight retained scores was 2/5, a new score of 3/5 adds one course point.
> A score of 2/5 or lower leaves the total unchanged.

Students below 20/40 take the [cumulative test](#reassessment-below-the-quiz-minimum) first.
If they pass that test, meet all other component minimums and still fall short overall, use the following rule when they choose the extra quiz.
A score of 3/5 or higher adds exactly one course point to the scaled cumulative test result.
A score below 3/5 leaves it unchanged.
Exclude this extra quiz from the best-eight calculation.

> **Example.**
> With 24/30 for labs, 20/40 from the cumulative test and 15/30 for a passing final, a 3/5 raises the quiz contribution to 21/40 and the course total to 60/100.

## Reassessment below the quiz minimum

Subject to university rules, students who earned less than 20/40 across their best eight quizzes take one 60-minute, closed-book paper test covering the whole course.
Use 20 one-point questions in the [regular quiz format](#quiz-weights), each with four options and one correct answer.
Multiply the number of correct answers by two to obtain the reassessment score out of 40.
The 50% minimum requires 10 correct answers out of 20.
The cumulative test is scored separately from the best-eight calculation.
A passing test replaces the original quiz contribution with the full scaled score, up to 40/40.

> **Example.**
> A student who originally earned 16/40 and answers 16 of 20 questions correctly earns 32/40 toward the course total.

If the student also fails the cumulative test, keep the higher of the two scores.

> **Example.**
> An original 16/40 and a reassessment of 6/20 (12/40) leave the quiz contribution at 16/40.
> The student still falls short of the 20/40 quiz minimum.

## Reassessment below the lab minimum

Subject to university rules, reopen all nine labs during a designated reassessment window for students who earned less than 24/30.
Students choose which labs to submit and may work on as many as they need.
Use the original checker, scoring rules and [lab weights](#lab-weights).
Keep the highest score from a single eligible complete attempt for each lab across both periods.
Recalculate the weighted total and apply the same 24/30 minimum.

Keep the submission interface, checker and [staging VMs](../delivery/lab-lifecycle.md) available during the window.

A student with 24/30 or more and a missing practical check only needs to complete the outstanding check or checks.
Keep the earned score and any completed check.
Students below 24/30 who also missed a check must satisfy both requirements.

## Lab submission web interface

Students use a course web interface to request official checks and view their results for labs 1–9.
The same interface handles [requests for individual practical checks](#requesting-a-practical-check).
The [exam submission](exam.md#lab-10) is separate from lab checking.

### Proposed student workflow

1. Select the lab and review the deadline, fork and submission commit.
   For labs 2–9, also show the assigned staging VM.
   Lab 1 uses the readiness file and GitHub workflow results.
2. Select **Run checks**.
   The service records the attempt, submission revision and request time and returns an attempt ID.
   Show queued and running attempts in the history so students can close the page and return later.
3. Show points earned and available for each requirement, with expected and observed results.
   Distinguish failed checks, blocked checks and grading service errors.
   List missing report items separately.
4. Show the latest result alongside the best complete attempt and identify which score counts.
   Let students retry before the deadline and revisit earlier diagnostics.

Keep the interface and attempt history independent of each student's VM.
If staging is unreachable, students should still be able to open the interface and see which check failed.
Test recovery by closing the browser during a run, reopening the attempt and confirming the result survives VM cleanup.

### Automatic peer review verification

For each lab, use the students’ linked GitHub accounts and registered forks to discover PRs and verify approval metadata through the GitHub API.
Look across the lab’s registered forks so replacement reviewers and groups of three work without a pairing change.

| Status            | Evidence for this lab                                                                   |
| ----------------- | --------------------------------------------------------------------------------------- |
| Approval received | Another student approved the student’s own PR into `main` in their registered fork.     |
| Approval given    | The student approved another student’s PR into `main` in that author’s registered fork. |

For approval received, compare the revision the reviewer approved with the latest PR head before merge.
Use the same [published report paths and file comparison](#matching-a-deployment-to-a-submission) as the deployment check.
An approval still covers the PR if the revisions match or differ only in designated report files.
If any other file differs, show the affected paths and require a fresh approval.
A report edit after a code change cannot restore an earlier approval while the code difference remains.
If the comparison is incomplete, show the approval as unverified.

For approval given, count a qualifying approval even if the author later changes the PR.
Apply this rule even when the site first discovers the approval after the change.
The author can obtain fresh approval from any available student working on the same lab.

Show both statuses and links to the matching PRs on the student’s lab page and the TA roster.
If discovery misses a review, let the student paste the relevant PR link and run the same verification on that PR.
A link alone does not establish approval.
Distinguish an unavailable GitHub check from a completed search that found no qualifying review.
Use the results for [early departure](#attendance-and-early-departure) and keep them separate from technical and report points.

### Deadline for official checks

An attempt is eligible if the course service receives the request before the deadline.
Show the server timestamp and submitted commit ID on the receipt.
Queued and running attempts remain eligible even when they start or finish after the deadline.
Score repository files, including the report, at the recorded commit even if the branch advances.

> **Example.**
> A request received on Thursday at 23:58 counts even if checks run on Friday from 00:03 to 00:08.
> The commit identifies the submitted files.
> It cannot establish which services were running on the VM at 23:58.

### Submission outages

Use course infrastructure monitoring to confirm when official submissions or the checker were unavailable.
Ordinary queue delays do not count as outages.
Extend the deadline for all affected students when a continuous outage of either service meets the applicable threshold.
Do not add separate interruptions together.

| Thursday    | Minimum continuous outage |
| ----------- | ------------------------: |
| 00:00–21:59 |                60 minutes |
| 22:00–22:59 |                30 minutes |
| 23:00–23:59 |                15 minutes |

If monitoring confirms that official submissions were unavailable at any point from Thursday 23:55 through the 23:59 deadline, grant an extension regardless of duration.
A checker-only outage in this interval still requires 15 continuous minutes.
How to apply the thresholds to an outage spanning two time bands remains open.

Use the later of the original deadline and 24 hours after the affected service recovers.

> **Example.**
> A checker outage from Thursday 23:10 to 23:25 meets the 15-minute threshold and moves the deadline to Friday at 23:25.

Course staff announce the revised deadline in Moodle and apply it on the SET site.
Students do not need to request individual extensions.

Use the same server receipt rule for the revised deadline.
Previously eligible attempts remain eligible, including queued and running attempts.
Students without a receipt must submit through the SET site after recovery and before the revised deadline.
A GitHub commit alone does not establish submission.

### Matching a deployment to a submission

For labs 2–9, compare the running build revision with the exact commit recorded on the receipt.
While a request is queued or running, show the expected commit and advise students to leave staging unchanged until the result arrives.
Students can continue working locally.

Accept an exact match.
When the IDs differ, show both and compare the two committed file trees using the course copy of the lab’s published report path list.
Exclude designated report files from build inputs and runtime configuration.
Accept the deployment if every difference is confined to designated report files.
For a rename, check both the old and new paths.
Any other difference, including a build or configuration change, blocks dependent staging checks.
Report the paths that require redeployment.
If either revision or the full comparison is unavailable, mark the match unverified and block dependent checks.
Always assess the report at the submitted commit and continue independent checks.
A successful response or matching VM checkout alone cannot establish a match.
Assess configuration and behavior as observed during the run.
Matching commit IDs cannot prove that runtime settings stayed unchanged while queued.

> **Example.**
> A lab could designate `REPORT.md` and a dedicated `report/screenshots/` directory.
> A student can deploy, capture screenshots, commit the report and submit without rebuilding.
> Changing a Compose file in the same commit requires redeployment.

## Automated lab checks

Allow unlimited attempts before the deadline.
Return diagnostic feedback after each attempt.
Keep the highest total from a single completed attempt for each lab.
Score technical checks and report completeness together for the same submission.
A completed attempt may include failed checks or a missing report.
An interrupted run or checker infrastructure error cannot replace an earned score.

> **Example.**
> An attempt with 90 technical points and no report earns 90/100.
> A later attempt with 75 technical points and a complete report earns 85/100.
> The recorded score stays at 90/100.

To earn 100/100, the student must meet both requirements in one attempt.

Prioritize the deployed system and its agreement with the intended configuration.
Treat PR approvals and CI history as secondary evidence.
They may help diagnose a mismatch.

For each staging lab, specify three things the checker can compare.

| Evidence                | Example for a deployment lab                                                                             |
| ----------------------- | -------------------------------------------------------------------------------------------------------- |
| Course requirement      | The API must be accessible through Caddy on the assigned VM port.                                        |
| Submitted configuration | The selected revision declares the intended port mapping and proxy route.                                |
| Running system          | The published port and route match the declaration, and an external request returns the expected result. |

Comparing the running system only with student-controlled files would accept a matching but incorrect configuration.
Checking only the endpoint could accept a temporary manual fix that disappears on redeployment.
Check the settings relevant to the lab and allow documented per-VM differences.
Avoid comparing secret values or requiring identical configuration text.
If build identity is unavailable, report the checkout and observed behavior separately.

Week 1 requires both passing [local readiness results](#local-readiness-in-week-1) and successful GitHub workflow checks for full technical credit.
From week 2, use [staging checks](../topics/integration.md#early-staging-exercises-proposal) for observable results.

### Checker transparency

Publish every graded check with the lab, including source code, test cases, expected results and point values.
Cover technical requirements and report completeness.
Use no hidden tests.
Supply instructions for running checks locally where practical and identify checks that require staging.

Run the official assessment from a course-controlled copy of the published version.
Changes in student forks cannot change the official scoring rules.
Keep grading infrastructure, credentials and student grade records private.
Record the lab revision, checker version, timestamp and results outside the disposable VM.

> **Example — Debugging Gym, week 7 pilot.**
> A submission records one student’s attempt at an exercise.
> Publish the rule that a second submission by the same student for the same exercise must leave the distinct student count unchanged.
> Check the relationship before and after a repeat submission using more than one dataset.

If inputs vary, publish the generator and its rules and report the exact failing case so students can reproduce it.
Keep fixtures isolated so retries start from equivalent conditions.

Passing establishes the tested behavior on those cases.
Students may optimize for known checks, so use changed cases in quizzes and the defense to assess generalization.
Distinguish a failed assertion, a check blocked by another failure and a checker infrastructure error.

### Technical partial credit

Allocate the 90 technical points across investigations according to their importance.
Within each investigation, assign points to a small number of observable requirements.
Award each requirement’s points when its check passes.
Run independent checks even if another check fails.
Report which prerequisite blocked any check that could not run.

> **Example.**
> A deployment investigation worth 30 points could use these checks.
>
> | Observable requirement                                                    | Points |
> | ------------------------------------------------------------------------- | -----: |
> | The running build matches the submission under the report path rule.      |     10 |
> | The active port mapping and Caddy route match the required configuration. |     10 |
> | A request from outside the VM returns the expected application response.  |     10 |
>
> If the first two checks pass and the external request fails, award 20/30 for this investigation.

Use the [revision match](#matching-a-deployment-to-a-submission) as a prerequisite for crediting observations to the submitted build.
Keep the 10 report points separate from the technical allocation.

### Week 7 counting checks

In the Debugging Gym pilot, each submission records one student’s attempt at an exercise.
Grade the deployed API on independent, published datasets for the same submitted revision.
Each letter denotes a student ID and each occurrence denotes one submission.
Check both exercises in the two-exercise cases so a constant response of two cannot pass them.

| Requirement        | Submissions to X | Submissions to Y | Checked count for X | Checked count for Y | Points |
| ------------------ | ---------------- | ---------------- | ------------------: | ------------------: | -----: |
| Exercise filtering | A, B             | C                |                   2 |                   1 |     40 |
| Distinct students  | A, A, B          | None             |                   2 |            Unscored |     40 |
| Both together      | A, A, B          | C                |                   2 |                   1 |     10 |

Run all three cases even when one fails.
Award the filtering and distinct-student checks independently.

> **Example — Debugging Gym, week 7 pilot.**
> A repair that filters correctly but still counts rows returns three for X in the combined case and keeps filtering credit.
> A repair that counts distinct students across all exercises passes the X check on the single-exercise dataset but would incorrectly return two for Y if it were scored.

Score only X on the single-exercise dataset to isolate duplicate counting.
Use the combined case to verify both behaviors together.

The [repository test and runtime inspection](../curriculum/weeks.md#verify-the-first-repair) guide the investigation.
Official technical credit depends on the observed API results.
Award each row’s points when all scored counts in that row match.
Add 10 points for a [complete report](#required-lab-reports) from the same attempt.

> **Example — Debugging Gym, week 7 pilot.**
> Passing only the filtering check with a complete report earns 40 + 10 = 50/100.
> Passing both isolated checks with a complete report earns 90/100 if the combined check fails.

## Required lab reports

Supply a lab-specific `REPORT.md` template in each repository.
Each student completes it in their own fork during the investigation.
TAs occasionally sample entries for feedback.
They can do this during a spot check.
Keep the [exam report](exam.md#proposed-report-in-the-assigned-repository) separate.

The proposed checker examines the submitted revision.

- Compare the report against the course copy of the template for that lab release.
- Flag missing sections, blank answers and unchanged answer placeholders.
- Where a file is required, check that the referenced file exists in the submitted tree.
  Validate the structure of machine-readable outputs separately.
- Return missing items by checkpoint and allow corrections before the deadline.
  Report completeness separately from the behavior and configuration results.

A complete report can contain an incorrect explanation.
Use changed cases in quizzes and the defense to assess reasoning.
A complete report earns the full 10% for completeness.
An incomplete or missing report at the submitted revision earns zero for that portion and leaves the attempt’s technical points intact.

> **Example.**
> Passing every technical check with an incomplete report earns 90 out of 100 for the lab.

Across the course, technical results account for 27 percentage points and report completeness accounts for 3.

Use a cropped screenshot only when the visual state matters.
Before publishing to a public fork, check for account details, tokens, cookies, private URLs and unrelated windows.
Never request raw terminal logs or environment dumps.

### Local readiness in week 1

Check the submitted readiness results and the GitHub workflow run for the submitted revision separately.
Count readiness outcomes toward technical credit and check the report template for completeness.
A reported failure can appear in a complete report.
Test a local readiness script that writes a small `readiness.json` alongside a supplied `REPORT.md` in the student's fork.
The student runs it from a fresh terminal after following the setup guide.
No inbound connection to the laptop is needed.

- Check project shell activation, Docker availability, application startup and access to a known seeded exercise on the local instance.
  Report each result as passed, failed or blocked by an earlier check.
- Save only a format version, lab release identifier, check identifiers, results and predefined diagnostic codes.
  Keep detailed diagnostics on the laptop.
  Let students inspect the file before committing it and replace it after a retry.
- Link the file from the report template and submit both through the usual PR.
  A course checker can validate the file and flag missing or failing checks for follow-up.
  Students can edit or copy the file, so even a valid all-pass submission cannot certify the laptop's state.
  A CI rerun exercises the runner's environment.

For later labs, time one short entry during an investigation using the [earlier Toolkit report](../../external/inno-se-toolkit/se-toolkit-lab-8/REPORT.md) as a reference.
Allow five minutes within the investigation budget and measure the actual time.
Use the entry to give feedback on the student’s interpretation.
Avoid duplicating output the checker already collects.

### Example report entry for week 2

A student updates the instructions page in Debugging Gym.

1. **Prediction** — After the merge and before redeployment, which instructions will the teacher see?
2. **Observation** — Record the actual link destination and the short revision shown by the last successful deployment.
3. **Interpretation** — Which action changed the page the teacher saw?

### Week 7 report after the first repair

In the Debugging Gym pilot, the dashboard should count distinct students for exercise X.
Each submission records one attempt.
Complete this entry in `REPORT.md` after [verifying the first repair](../curriculum/weeks.md#verify-the-first-repair) and before investigating the remaining discrepancy.
Keep each answer brief.

1. How many students does the dashboard show for X?
2. How many submissions did the repository return for X on this request?
3. Why can the repository integration test pass while the dashboard count is wrong?
4. Where do you suspect the remaining fault is, and how would it explain the count?
5. What would you inspect next, and what would you expect to see if your hypothesis is correct?

The checker verifies completeness only.
When sampling entries, TAs can ask how a different observation would change the student’s hypothesis.
A prediction that later proves wrong can still lead to a useful check.

## Attendance and early departure

In labs 1–9, stay until the session ends unless a TA confirms that you may leave early.
Ask the TA to check your status on the assessment site before leaving early.
All required technical checks must pass and the report must be complete in the same official attempt.
Obtain approval on your PR and review another student’s PR for this lab.
If your partner is absent or still working, [arrange a replacement review](../delivery/collaboration.md#when-a-partner-is-absent-or-still-working) yourself.
Before leaving early, complete every practical check due today or overdue from an earlier lab.

> **Example.**
> If you missed your week 3 check, complete it before leaving week 4 early even if no new check is scheduled.

A request for a future check is optional and does not prevent early departure.
A guided demonstration counts.
At the end of the lab, scan the university attendance QR code before leaving, even if work or a check remains outstanding.
If you take a break, return in time to scan.
The usual submission deadline still applies.

At the start of labs 2–9, tell students who is scheduled for a check.
Prioritize students who missed a check at the next opportunity.
A missed check remains pending for follow-up.
The quality of a demonstration does not affect grades or permission to leave.

For early departure, use the [staff roster](#spot-check-roster) to review the current lab and confirm that required work, peer review and all practical checks due today or overdue are complete.
Show technical results, report completeness and the assigned lab and completion status for each practical check.
Keep readiness at **In progress** while any check due today or overdue remains pending, including while the student is queued.
Show [approval received and approval given](#automatic-peer-review-verification) separately, allowing different peers for each role.
Distinguish pending results, failed checks and infrastructure errors.
A pending run alone does not establish completion.
If an infrastructure failure or checker outage prevents verification, the TA may allow early departure after reviewing the available evidence.
This exception changes neither the recorded results nor the grading rules.

### Recording lab attendance

Display the university attendance QR code at the end of the session.
When granting early departure, mark the student present manually in the university system before they leave.
This also applies when granting an infrastructure exception.
Students who leave without permission and miss the scan remain unmarked.

Record attendance for university purposes only.
SET has no attendance minimum, grade deduction or make-up demonstration for an absence.
The usual lab deadlines, [quiz scoring](#quiz-weights) and follow-up for missed formative checks still apply.

The SET roster shows readiness for the current session.

| Status         | Meaning                                                               |
| -------------- | --------------------------------------------------------------------- |
| In progress    | At least one requirement is incomplete or awaiting verification.      |
| Ready to leave | All requirements are complete. The student still needs TA permission. |

Keep attendance in the university system only.
The SET site has no departure approval button and stores no permission record or approval timestamp.

The [supervised exam and individual defense](exam.md) follow their own schedule.

## Formative practical checks

Conduct brief individual demonstrations during ordinary lab work.
Participation in both checks is required to pass labs.
An incorrect answer carries no penalty.
Guide the student through the demonstration and count it as complete.
The checks carry no points, and a suggestion for further practice does not reopen a completed check.

### Eligible practical checkpoints

For each required investigation in labs 2–9, the instructor designates at least one checkpoint where a student can demonstrate the [skill for that period](#frequency).
Label each checkpoint **Practice** or **Eligible for a practical check** in the student tasks and instructor guide.

- **Practice** — Students can try the prompt and ask for help at any time.
  Completing this step alone does not satisfy the required check.
- **Eligible for a practical check** — Students can [request a TA check on the SET site](#requesting-a-practical-check) here.
  The TA chooses a published question and may ask a follow-up.
  Guide students who are struggling through the eligible demonstration and record it as guided.

In week 7 of the Debugging Gym pilot, opening pgAdmin and running the supplied query alone are practice.
Students can demonstrate [the first repair](#verify-the-first-repair) or [verify that a repeat attempt leaves the student count unchanged](#verify-the-second-repair).
One demonstration completes the check for the period.

### Requesting a practical check

Use the SET site for all student requests for a practical check, even when the TA is nearby.
During an [assessment site outage](#offline-practical-checks), the TA works from the group roster.
Raise your hand for questions or technical help.
A raised hand does not reserve a place in the check queue.

On the SET site, show each student their own scheduled lab and completion status for each period.
List the current lab’s eligible checkpoints with their published questions.
You can request a check before your scheduled lab within the same period (weeks 2–5 or weeks 6–9).

> **Example.**
> If you are scheduled for week 5 and complete the check in week 3, you do not need another check in week 5.
> Your weeks 6–9 check remains separate.

If the TA cannot fit in your early request, keep your original scheduled lab.

1. When you reach an eligible checkpoint, select it and choose **Request TA check**.
2. Check that the site shows **Queued** alongside your selected checkpoint.
   Continue working while you wait.
3. If you reach another eligible checkpoint, you can select it and choose **Update checkpoint**.
   You keep your place in the queue.
4. When the TA visits, demonstrate the step and respond to the question they choose.
   The site shows **Complete** once the TA records the demonstration.

If you need a break, you can select **Cancel request** before leaving.
If you are away when the TA visits, the TA removes your request and moves to the next student.
In either case, select **Request TA check** when you return to join the back of your queue section.
Your check remains pending and you lose no points.

Show the group’s request queue on the [TA roster](#spot-check-roster) with each student's name and selected checkpoint.
Use two sections, each ordered by request time.

1. **Scheduled and overdue** — Serve students due today and those making up a missed check first.
2. **Early requests** — Serve these students when time permits and no priority requests are waiting.

Alongside the queue, list scheduled students who have yet to request a check so the TA can visit them and offer guidance.
Update the checkpoint on the existing request and show the change on the TA roster.
Keep the original request time and position within the section.
When the TA records completion, record the checkpoint actually demonstrated and remove the request from the queue.
If the student has moved on, the TA may choose another completed eligible checkpoint.
If the lab is finished, the TA can ask the student to reproduce a relevant operation.
Follow the [missed check procedure](#missed-practical-checks) for scheduled or overdue checks that remain incomplete.

A queued request leaves the check pending for the [weekly Moodle export](#moodle-grade-export).
An optional early request does not make a future check due today for [early departure](#attendance-and-early-departure).
Only the TA can record completion.

### Balancing help and practical checks

Use your judgment when deciding whether to answer a question or take the next queued check.
Give priority to students who cannot continue.

> **Example.**
> Help a student who cannot connect to staging before visiting someone who can continue the investigation while waiting.

Review the queue regularly so required checks do not accumulate near the end of the lab.
When resuming checks, keep the existing queue order.

### TA-initiated checks

While circulating, a TA who notices that a student with a scheduled or overdue check has reached an eligible checkpoint may offer to conduct the check on the spot.
Start an unqueued check only when both sections of the queue are empty.

> **Example — Debugging Gym, week 7 pilot.**
> After a student verifies the exercise filter, ask them to show the evidence.

Record the demonstration directly on the roster without requiring a website request.
TAs need not monitor every student's progress.

### Choosing a question

Course staff organize the same questions by checkpoint in the student task text and the instructor guide.
Start by asking “What have you done so far?”
For a required check, choose a question at a completed eligible checkpoint.
If none is ready, offer guidance, use an eligible checkpoint from an earlier lab for the same period or return later.

Include all four fields below for each question in the instructor guide.

#### Worked example — Deployment questions

| Completed milestone | Demonstration request                                                       | Satisfactory response                                                                      | Suggested hint                                |
| ------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | --------------------------------------------- |
| Connected to the VM | Show how you know which machine this shell is running on.                   | The student checks the host identity and compares it with the assigned VM.                 | Where can you find the expected host name?    |
| Application started | Which container is running the backend? Show how you know.                  | The student identifies the backend in the container list and interprets its current state. | Which column tells you the container’s state? |
| Application started | What evidence would tell you whether the backend is responding to requests? | The student sends a request to the backend and shows the response.                         | What can you observe from the client?         |

#### Verify the first repair

**Eligible for a practical check**

In Debugging Gym, each submission records one student’s attempt at an exercise.
Use the [week 7 checkpoint](../curriculum/weeks.md#verify-the-first-repair) before the student investigates the service calculation.

| Completed milestone          | Demonstration request                                                                      | Satisfactory response                                                                                                                                                                                           | Suggested hint                                                      |
| ---------------------------- | ------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Verified the exercise filter | Show me the evidence that the first repair worked. Why is the displayed count still wrong? | The student matches the fresh request to its OpenObserve event and shows that all three submissions belong to X. They identify two distinct student IDs and explain that counting attempts would produce three. | Compare the submission IDs and student IDs for X. Which ID repeats? |

Accept counting attempts as a hypothesis at this point.
The repository test checks which submissions were returned.
Students confirm the service calculation in the next investigation.

#### Verify the second repair

**Eligible for a practical check**

In Debugging Gym, a repeat submission is another attempt by the same student at the same exercise.
Use the [repeat-submission checkpoint](../curriculum/weeks.md#verify-the-second-repair) while the extra attempt is visible.

| Completed milestone          | Demonstration request                                                                             | Satisfactory response                                                                                                                                                           | Suggested hint                                                                                              |
| ---------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Verified a repeat submission | Show me how you verified that another submission was stored without increasing the student count. | The student shows the fourth submission for X in pgAdmin, matches its student ID to an earlier attempt and shows that the refreshed dashboard still reports two students for X. | If the submission had never been saved, what would the dashboard show? Where could you tell the difference? |

If the student has reset the fixture, use another completed eligible checkpoint or repeat the submission if time permits.

### Placement in lab tasks

Publish the exact spot-check questions under “Check your understanding” immediately after the relevant checkpoint.
Show the eligibility label next to the prompt so students know when they can request a check.
Keep the expected observations and suggested hints in the instructor guide under the same checkpoint heading.
Students can use the questions for practice without writing answers or waiting for a TA.

> **Example.**
>
> **Checkpoint — Application started**
>
> **Eligible for a practical check**
>
> **Check your understanding**
>
> A TA may ask you to demonstrate one of these during the lab.
> No written answers are required.
>
> - Which container is running the backend?
>   Show how you know.
> - What evidence would tell you whether the backend is responding to requests?

### Frequency

Plan two individual checks per student, one in each of the following periods.
The SET site automatically assigns each student one lab per period within their group.
Shuffle the group roster independently for each period and distribute students evenly across its four labs.
Weekly assignments must differ in size by at most one student.

> **Example.**
> For a group of 25, one lab has seven students and the other three have six.

At the start of the course, publish both assignments to each student and the group schedule to the TA.
Keep the published assignments stable and record the actual check separately.
Exclude students who completed the period early from the list of checks due on their assigned day.

- Weeks 2–5 — Ask the student to find their running service or identify the checked-out revision and show how they verified it.
- Weeks 6–9 — Ask the student to repeat a request and locate its corresponding parameter, database record or log entry.

### Missed practical checks

If a queued student is away, [remove the request](#requesting-a-practical-check) and wait for the student to rejoin the queue.
If a scheduled student has yet to request a check and is away, offer guidance when they return.
If no time remains, keep the check pending and prioritize it at the next opportunity.
Scanning the attendance QR code does not complete a check.
Use subsequent labs first, even after the original period ends.

In weeks 6–9, a TA may handle an overdue first-period check and a scheduled second-period check in one visit.
Ask for a separate demonstration for each period.

> **Example — Debugging Gym, week 7 pilot.**
> The student can show how they verified the running service’s revision, then trace a fresh dashboard request to its OpenObserve event.

Record each demonstration against its own period on the [TA roster](#spot-check-roster).
If the student completes only one, keep that completion and leave the other check pending.

Plan for outstanding demonstrations when [testing exam capacity](../course-decisions/cdr/CDR-004.md#lab-time).
Check whether staff can offer a separate visit without interrupting supervised work or reducing exam time.
Choose a [prompt for each missed period](#frequency) and record each completion separately.

- Weeks 2–5 — “Show me how you verified which revision you have checked out.”
- Weeks 6–9 — “Repeat a request and show me how you matched it to a log entry or database record.”

A student who missed both checks demonstrates both skills.
The exam defense alone does not complete a practical check.
Offer remaining checks during formal reassessment, subject to university rules.

### Spot-check roster

Give TAs a group roster in the assessment web interface with one row per student and separate columns for weeks 2–5 and weeks 6–9.
For each period, show the assigned lab, the check status, the actual lab and checkpoint observed, and an optional follow-up note.
Count both independent and guided demonstrations as completed checks for that period.
For a guided demonstration, mark the check as guided and set a separate follow-up flag.
Let the TA find students still waiting for a check and those who need another visit, including students whose check is complete.
A substitute TA covering the group can use the same roster.
Show [early departure information](#attendance-and-early-departure) alongside checks due today and overdue checks from both periods.

Let TAs select the checkpoint and status and complete the check without typing.
Keep the roster, follow-up flags and internal notes visible only to staff.
Record an infrastructure problem separately so the next TA knows why the demonstration was interrupted.
Use only completion for each period when deciding whether the student passes labs.
Keep the level of help and follow-up notes out of that decision.

### Offline practical checks

Before each lab, download a staff-only copy of the group roster.
Include student names and IDs, assigned labs and completion status for both periods.
Highlight checks due today and overdue checks.

If the SET site goes down, use the roster to visit students at eligible checkpoints.
Give scheduled and overdue checks priority.
Record the period, actual lab, checkpoint and whether the demonstration was independent or guided.
Mark an interrupted demonstration as pending if the student could not complete it.
Use the offline record when reviewing [early departure](#attendance-and-early-departure).

After recovery, compare the offline entries with the live roster and enter any missing completions before the next [Moodle export](#moodle-grade-export).
Preserve checks already recorded online and clear queued requests for completed checks.
Students who completed a demonstration offline do not need to repeat it.

### Giving feedback

Give verbal feedback during the check.
A TA may also add a short practice suggestion in a separate field visible to that student in the web interface.

> **Example.**
> “Try finding the database container using the same steps you used for the backend.”

The student can act on the verbal feedback even if the TA leaves the field blank.

Allow the wiki and supplied instructions.
When assessing independent command-line work, give a changed case that leaves the operation and target for the student to select.
Looking up syntax is allowed.
If the TA supplies the operation, record the demonstration as guided.
Each student operates the tools and answers individually.
The TA asks for one changed input, observes the action and records whether the student connected the observation to the question.
If help was needed, revisit the skill with a different case when possible.
Record infrastructure failures separately.

> **Example.**
> At two minutes per check, 25 students × 2 checks take 100 TA minutes per group across eight labs, about 12–13 minutes per lab before follow-up visits and transitions.
> A TA covering two groups spends 200 minutes on these checks across both groups.

These samples support narrow claims about the observed actions.
They cannot certify every practical outcome.
