# Assessment and passing criteria

## Agreed grading model

Compute each component as a percentage, then calculate the course score as 0.30 × labs + 0.40 × quizzes + 0.30 × final project and defense.
Passing requires both the overall pass mark and the minimum aggregate score in each of the three components.
There is no separate practical demonstration hurdle.
The cross-boundary investigation remains a required part of the final assignment and is assessed within that component.
The numerical thresholds below are proposals for discussion.
Confirm the institutional pass mark and reassessment rules before publication.

## Candidate minimums

| Component | Proposed floor | What it establishes |
| --- | --- | --- |
| Labs | 70% of available lab points | Repeated delivery of working results across the course. |
| Quizzes | 50% of available quiz points overall | A minimum level of individual conceptual performance across nine quizzes. |
| Final project and defense | 50% of available points | The student can present and defend a diagnostic explanation. |

Apply the course pass mark separately.
At the three floors the weighted score is 56%.
For an illustrative overall pass mark of 60%, these minimums alone would be insufficient.
Check unrounded scores against the floors.
Avoid separate pass hurdles for each quiz.
Inspect quiz difficulty and the effect of guessing before settling the quiz minimum.

## Automated lab checks

Allow unlimited attempts before the deadline.
Return diagnostic feedback after each attempt.

Prioritize the deployed system and its agreement with the intended configuration.
Treat PR approvals and CI history as secondary evidence.
They may help diagnose a mismatch.

For each staging lab, specify three things the checker can compare.

| Evidence | Example for a deployment lab |
| --- | --- |
| Course requirement | The API must be accessible through Caddy on the assigned VM port. |
| Submitted configuration | The selected revision declares the intended port mapping and proxy route. |
| Running system | The published port and route match the declaration, and an external request returns the expected result. |

Comparing the running system only with student-controlled files would accept a matching but incorrect configuration.
Checking only the endpoint could accept a temporary manual fix that disappears on redeployment.
Check the settings relevant to the lab and allow documented per-VM differences.
Avoid comparing secret values or requiring identical configuration text.
If build identity is unavailable, report the checkout and observed behavior separately.

Some labs may assess local work before staging is introduced.
Define evidence for those labs separately.

Proposed transparency policy — publish the behavioral checks, expected results and scoring criteria with the lab.
Students can run them locally where practical and inspect why a check failed.
Keep the grading service, its credentials and grade recording separate.
Use a course-controlled copy of the published checks for the official run.
Record the lab revision, checker version, timestamp and results outside the disposable VM.

For example, publish the rule that adding a second submission by the same student must leave the distinct student count unchanged.
Check the relationship before and after a repeat submission using more than one dataset.
If the official run varies inputs, document the allowed variation and report the failing case.
Keep fixtures isolated so retries start from equivalent conditions.

Passing establishes the tested behavior on those cases.
Students may optimize for known checks, so use changed cases in quizzes and the defense to assess generalization.
Distinguish a failed assertion, a check blocked by another failure and a checker infrastructure error.
Pilot partial credit and decide which attempt counts before publishing the grading rules.

## Proposed practical checks

Pilot two brief demonstrations per student during ordinary lab work.
Keep them formative until timing and consistency are established.

- Weeks 2–5 — Ask the student to find their running service or identify the checked-out revision and show how they verified it.
- Weeks 6–9 — Ask the student to repeat a request and locate its corresponding parameter, database record or log entry.

Allow the wiki and supplied instructions.
Each student operates the tools and answers individually.
The TA asks for one changed input, observes the action and records whether the student connected the observation to the question.
If help was needed, give feedback and revisit the task later.
Record infrastructure failures separately.
At two minutes per check, 25 students × 2 checks take 100 TA minutes across eight labs, about 12–13 minutes per lab before retries and transitions.
These samples support narrow claims about the observed actions.
They cannot certify every practical outcome.
