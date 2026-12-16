# Final project proposal

Each student introduces a defect into Debugging Gym itself and records a demonstration of how to diagnose and repair it.
The investigation must cross at least one architectural boundary.
The student submits the recording in advance and the TA assesses it before the individual live defense.
Students may invite a partner to try solving the exercise.
A partner attempt is optional and has no bearing on the grade.
The recording establishes that a diagnostic path exists.
How easily a newcomer could discover that path remains untested.
The defense probes their understanding of the system when one observation changes.
A rehearsed solution to a self-authored bug provides limited evidence of independent diagnosis of unfamiliar failures.

## Starting repository

By week 6, staff publish a dedicated Debugging Gym repository for the final project.
All students start from the same tagged commit and record its commit ID in their submission.
The release includes the working application, pinned dependencies, setup instructions, architecture documentation, seed data and passing tests.
Staff verify a fresh checkout and the documented user journeys before release.
The starting version contains no deliberately introduced defects.

Students can explore the repository before the workshop.
Before introducing a defect, check the expected behavior on the published revision.
Use that revision as the reference when explaining the change and verifying the repair.
Later updates to individual labs leave the project baseline unchanged.

## Demonstration environment

Choose the laptop or the assigned staging VM according to the defect.
One environment is sufficient.
Identify it in the setup instructions and show where the observations came from.

- **Local example** — Compare the exercise ID in a browser request with the value received at a backend breakpoint.
- **Staging example** — Compare a request from the laptop with the corresponding Caddy log entry and the response from the upstream service on the VM.

Apply the same rubric in either environment.
The student must connect evidence from both sides of a relevant boundary, explain the repair and verify both cases.
Using staging earns no extra credit.

## Candidate outcomes and evidence

| Outcome | Revised Bloom level | Evidence for a pass |
| --- | --- | --- |
| Design a debugging exercise | Create | A new failure scenario has a clear expected behavior, a reproducible trigger and observable clues that distinguish plausible causes. |
| Trace a failure across an architectural boundary | Analyze | The student identifies what passes between two components or environments and uses evidence from both sides to narrow the diagnosis. |
| Explain how the defect produces the symptom | Understand | The student connects the changed behavior to the symptom and explains why one other input still works. |
| Distinguish competing explanations | Analyze | When the TA changes one observation, the student revises the diagnosis or defends it and selects a check whose possible results distinguish the remaining explanations. |
| Explain a repair | Understand | The student identifies the behavior restored by the repair and explains why it resolves the symptom. |
| Verify a repair | Apply | The student repeats the failing case and a relevant unaffected case after repair, then compares actual and expected results. |

## Proposed submission

Submit the recording and a link to your GitHub repository through Moodle 48 hours before your group’s defense session.
Keep the technical documentation in GitHub.
Use a link pinned to the submitted revision so the TA can find the same documentation later.

1. In GitHub, write a bug report with the baseline commit ID, demonstration environment, setup instructions, expected behavior and symptom.
   Omit the diagnosis.
2. Push two Git commits starting from the shared baseline.
   Introduce the defect in the first commit and repair it in the second.
   A revert commit is a valid repair.
   In a separate section of the GitHub documentation, include links to both commits, the triggering input, a comparison case and a short explanation of the evidence.
   Keep both commits accessible through assessment.
   No separate patch files are required.
3. Record a demonstration of up to five minutes.
   Show the failure and use observations available in the broken system to distinguish the cause from a plausible alternative.
   Explain what each observation establishes before revealing the change.
   You may reverse your change or implement another repair.
   Explain why the repair restores the intended behavior.
   Rerun the triggering input and the unaffected comparison case and compare each result with its expected outcome.
4. If you asked a partner to try solving the exercise, mention the request in Moodle even if they never attempted it.
   A sentence such as “I asked a partner to try this exercise” is enough.
   No partner name, solution or testimonial is required.
5. Answer one changed scenario in a short individual defense.

Apply the same grading criteria to both repair methods.
A reversal can earn full credit when the student explains and verifies it.
To credit diagnosis, identify the observation in the recording that helps locate the fault independently of the author revealing the patch.
For example, showing a wrong count and then reverting a commit skips this step.

Judge creativity by the diagnostic problem the student designed.
A one-line change can earn full credit.
Renaming a lab example without changing the reasoning required gives little evidence of original design.
Avoid rewarding obscure syntax, video production or time spent searching.

### Reproducing the submitted states

Use the submitted commit IDs to select each state in a clean checkout.
Apply the documented setup and start each run from equivalent data.
Rebuild or restart affected services as needed and confirm which version is running.

| Revision | Triggering input | Comparison case |
| --- | --- | --- |
| Published baseline | Expected behavior | Expected behavior |
| Defect commit | Reported failure | Expected behavior |
| Repair commit | Expected behavior restored | Expected behavior preserved |

A revert can leave the baseline and repaired files identical.
Compare each successive pair of commits to see the defect and its reversal.

## Final grading rubric

Award whole points for the highest level demonstrated in each row.
Score each criterion independently and add the five scores.
Use the submitted materials for the first eight points and the live defense for the last two.
The maximum is 10 points, worth 30% of the course grade.

| Criterion | 0 points | 1 point | 2 points | 3 points |
| --- | --- | --- | --- | --- |
| Exercise design and reproducibility | The defect cannot be reproduced from the submission. | The defect is reproducible but poorly specified or trivial to diagnose. | A reproducible trigger and clear expected behavior create a meaningful choice between plausible causes. | — |
| Investigation | No relevant diagnostic evidence. | Relevant observations leave the fault unresolved or cover only one side of the boundary. | Matched evidence from both sides of a relevant boundary narrows the diagnosis. | The paired evidence distinguishes competing explanations and identifies the fault. |
| Root cause explanation | The explanation is missing or incorrect. | The student identifies the fault but only partly explains its consequences. | The student traces the fault to the symptom and explains why the comparison case behaves differently. | — |
| Repair and verification | The repair, explanation or verification of either case is incomplete. | The student explains why the repair works and verifies the expected results for both cases. | — | — |
| Individual defense | The student cannot reason about the changed observation. | The student gives a partly correct answer or needs substantial prompting. | The student independently revises or defends the diagnosis and proposes a useful next check. | — |

For example, scores of 2, 2, 2, 1 and 1 total 8/10 and contribute 24 percentage points to the course grade.
A student who correctly explains the fault after reading the diff can earn explanation points even if their investigation lacked evidence from both sides.
In that case the investigation earns at most one point.

## Passing the final

Students must meet all three minimums in the same assessment.

- Earn at least 5/10 overall.
- Earn at least 2/3 for investigation by using evidence from both sides of a relevant boundary to narrow the diagnosis.
- Earn at least 1/2 for the individual defense.

Record the five scores and the pass decision separately.
If a minimum is missed, identify it in the feedback.
For example, a student who earns all eight recording points and zero for the defense scores 8/10 and fails the final.
A student with scores of 1, 2, 1, 0 and 1 earns 5/10 and passes the final.
The [other course requirements](assessment.md#passing-criteria) still apply.

## Targeted reassessment

Subject to university reassessment rules, students may keep the original defect unless it prevents them from meeting the rubric.
Use the same rubric and all three passing minimums on reassessment.

| Missed minimum | What to repeat |
| --- | --- |
| Defense below 1/2 | Repeat the individual defense with a different scenario. If this is the only shortfall, keep the recording and its scores. |
| Investigation below 2/3 | Improve the investigation, submit a new recording and defend the revised evidence. |
| Overall score below 5/10 | Revise the project using the rubric feedback and resubmit the affected materials for assessment. |

When several minimums are missed, address them together in one reassessment.
For example, a student who misses both investigation and defense submits one revised recording and completes one defense with a new scenario.

## Mandatory boundary requirement

Choose one interaction relevant to the symptom, such as browser and API, service and database, or container and host filesystem.
Show what one side sends, returns or stores and what the other side receives, displays or reads for the same case.
Explain how the comparison changes which causes remain plausible.
One tool can expose both sides.
The defect itself can be confined to one component.

For the TA, record the boundary, the paired observations and the conclusion they support.
A diagram alone or an unrelated second inspection fails this requirement.
Practice this comparison in a guided lab and again with the inspection points left to the student.

## Marking diagnostic reasoning

Use two questions when marking the recording.
One observation can answer both.

1. **What did the evidence distinguish?**
   The student names two causes consistent with the initial symptom, predicts how their observations would differ and shows the actual result.
   Both causes must be possible in the supplied system.
2. **What explains the failure?**
   The student identifies the faulty behavior and explains how it produces the observed difference between the failing and comparison cases.
   Locating the problem somewhere in a service is insufficient.

Record a timestamp and a short reason for each judgment.
Award no extra credit for additional commands, tools or components.
During the defense, change the decisive observation and ask which conclusion the student would revise and what they would inspect next.

## Calibration example

A card should count distinct students per exercise.
A student makes it count submissions instead.
The supplied sample has one submission per student, so the card initially appears correct.
The solver can trigger the discrepancy with a second submission and compare the HTTP response with the submission records.

| Evidence in the recording | TA judgment |
| --- | --- |
| Refreshes the page, replays the request and reads the same wrong value in a log. | Repetition alone establishes reproducibility. Ask what different result a competing cause would predict. |
| Shows that the response already contains three when a display-only error would leave it at two. | Establishes that the display alone cannot explain the error. The source of the incorrect value remains open. |
| At a breakpoint, shows the service receiving student IDs A, A, B and returning the length of that list. Explains that a display-only error would leave the service result at two and why A, B hides the defect. | Explains the computation. This service-only inspection fails the boundary requirement. |
| Also matches the displayed three to the three in the API response for the same exercise and explains why that rules out a display-only error. | Together with the breakpoint evidence, meets the diagnostic reasoning and boundary requirements. |

For full repair credit, the student can reverse the change and explain that counting distinct IDs counts A only once.
They then show that A, A, B now gives two and A, B still gives two.

The TA asks what changes if the response already contains the correct count.
A satisfactory answer checks that the response corresponds to the displayed exercise and explains how to test whether the page renders stale or incorrectly transformed data.
Accept other checks if the student explains which observation would distinguish competing causes.

## Project workshop and defense schedule

Lab 9 closes at the start of session 10, before students begin the workshop.
This follows the sequence in the [Toolkit hackathon](../external/inno-se-toolkit/se-toolkit-hackathon/README.md) and its [two-session plan](../external/inno-se-toolkit/meetings/week-8/meeting-3/report.md#L523).
Keep the existing nine graded labs and nine quizzes.

| When | Student activity |
| --- | --- |
| Start of session 10 | Submit lab 9 and take the last conceptual quiz (15 minutes). |
| Next 15 minutes | Sketch a symptom, the boundary involved and one comparison case. |
| Next 130 minutes | Implement and test the defect while the TA circulates for individual feedback. |
| Last 20 minutes | Rehearse the demonstration and check whether the evidence distinguishes two plausible causes. |
| After the workshop | Finish the exercise and submit the recording 48 hours before session 11. |
| Session 11 | Attend an individual defense. There is no quiz, report or lecture. |

At three minutes per student, initial consultations take 75 of the 130 minutes.
Each student must consult the TA about their idea, normally during the workshop.
Students can start implementing immediately and continue while waiting for their turn.
The TA flags risks and gives advice.
Students decide how to respond and remain responsible for meeting the assessment criteria.
No approval is required.
The TA asks what crosses the boundary and which observation would rule out an alternative explanation.
Students may work with or without an agent under the same evidence and defense criteria.

Budget five hours outside class for project preparation, refinement and recording.
Pilot the work needed between the workshop and the recording deadline.

### If you miss the workshop consultation

Complete a written consultation with your TA before submitting the final project.
Send a short proposal as soon as you know you will miss the workshop, or promptly afterward if the absence was unexpected.

1. What should happen, and what input triggers the defect instead?
2. Which boundary does the investigation cross, and what can you observe on each side?
3. What comparison case helps distinguish the cause from another plausible explanation?

Continue implementing while the TA reviews your proposal.
The TA replies with feedback on feasibility and the planned evidence.
The exchange completes the consultation without a separate approval step.
Allow time for that exchange before the recording deadline, 48 hours before your group's defense session.

## Feasibility and open decisions

At 25 students per TA, five minutes of video and two minutes of marking each require 175 minutes outside the lab.
Schedule six minutes per student including transitions, leaving 30 minutes for delays in a three-hour session.
Each student attends one slot and has no further submission.
Confirm the timetable and staffing for the additional session.
