# Final project proposal

Each student introduces a defect into Debugging Gym itself and records a demonstration of how to diagnose and repair it.
The investigation must cross at least one architectural boundary.
No peer attempt or testimonial is required.
The recording establishes that a diagnostic path exists.
How easily a newcomer could discover that path remains untested.
The defense probes their understanding of the system when one observation changes.
A rehearsed solution to a self-authored bug provides limited evidence of independent diagnosis of unfamiliar failures.

## Candidate outcomes and evidence

| Outcome | Revised Bloom level | Evidence for a pass |
| --- | --- | --- |
| Design a debugging exercise | Create | A new failure scenario has a clear expected behavior, a reproducible trigger and observable clues that distinguish plausible causes. |
| Trace a failure across an architectural boundary | Analyze | The student identifies what passes between two components or environments and uses evidence from both sides to narrow the diagnosis. |
| Explain how the defect produces the symptom | Understand | The student connects the changed behavior to the symptom and explains why one other input still works. |
| Distinguish competing explanations | Analyze | When the TA changes one observation, the student revises the diagnosis or defends it and selects a check whose possible results distinguish the remaining explanations. |
| Verify a repair | Apply | The student repeats the failing case and a relevant unaffected case after repair, then compares actual and expected results. |

## Proposed submission

1. Submit a bug report with a starting version, setup instructions, expected behavior and symptom.
   Omit the diagnosis.
2. Give the TA a reproducible way to introduce and reverse the defect, a triggering input, a comparison case and a short explanation of the evidence.
3. Record a demonstration of up to five minutes.
   Show the failure and use observations available in the broken system to distinguish the cause from a plausible alternative.
   Explain what each observation establishes before revealing the change.
   Restore correct behavior and rerun both cases.
4. Answer one changed scenario in a short individual defense.

For the TA, a visible before-and-after result establishes that the repair changed behavior.
To credit diagnosis, identify the observation in the recording that helps locate the fault independently of the author revealing the patch.
For example, showing a wrong count and then reverting a commit skips this step.

Judge creativity by the diagnostic problem the student designed.
A one-line change can earn full credit.
Renaming a lab example without changing the reasoning required gives little evidence of original design.
Avoid rewarding obscure syntax, video production or time spent searching.

## Mandatory boundary requirement

Choose one interaction relevant to the symptom, such as browser and API, service and database, or container and host filesystem.
Show what one side sends, returns or stores and what the other side receives, displays or reads for the same case.
Explain how the comparison changes which causes remain plausible.
One tool can expose both sides.
The defect itself can be confined to one component.

For the TA, record the boundary, the paired observations and the conclusion they support.
A diagram alone or an unrelated second inspection fails this requirement.
Practice this comparison in a guided lab and again with the inspection points left to the student.

## Proposed minimum for diagnostic reasoning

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

The TA asks what changes if the response already contains the correct count.
A satisfactory answer checks that the response corresponds to the displayed exercise and explains how to test whether the page renders stale or incorrectly transformed data.
Accept other checks if the student explains which observation would distinguish competing causes.

## Feasibility and open decisions

At 25 students per TA, five minutes of video and two minutes of marking each require 175 minutes outside the lab.
A three-minute defense plus one minute for transitions per student uses 100 minutes of a 180-minute lab.
Schedule a self-directed activity for other students and allow time for the quiz.
Recordings must arrive before the defense if the TA is to prepare a question.

Decide whether students must write a repair beyond reversing their own change.
Include a small practice task before grading that ability.
