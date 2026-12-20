# C002 — Independent investigation in a familiar application

Course design direction, 20 December 2026.
The application choice and assessment logistics need a pilot.

## Why change the project?

To assess [independent diagnosis](C003-competencies.md), students need to know the application well enough to recognize unexpected behavior.
Given [students’ starting skills](../constraints.md#con-002), teaching the tools leaves little [practice time](../constraints.md#con-007) for learning an unfamiliar product.
Debugging Gym combines editor integration, workspaces, submission processing and instructor workflows.
A first-year student could spend most of an investigation learning how the product works.
A student who plants their own defect also starts with knowledge of the cause.

## Teaching project to pilot

To test whether [students can understand the system](../constraints.md#con-004), pilot [Lecture Polls](https://github.com/inno-s27-set/lecture-polls).
A teacher opens and closes a question.
Students vote and may change their choice while voting is open.
Only the latest choice counts.
After closure students can see results, and only the owner can manage the poll.
Start with seeded users and page refreshes.
Defer live updates, registration and external integrations.

Begin with Python functions and add storage and HTTP as students learn to inspect them.
Keep one traceable path from browser through API and service to SQL.
Retain staging exercises for deployment, persistence and networking.
Before introducing a defect, use [QR-001](https://github.com/inno-s27-set/lecture-polls/blob/main/docs/quality-requirements/QR-001.md) to check whether students can predict the tally after a changed vote and trace the request to the stored state without hints.
If they can predict the result but lose the trace, review where the implementation obscures the voting rule.
Use the existing Gym labs as examples of skills to transfer.
Replacing every lab and its assessment evidence is a separate curriculum revision.

## Assessment consequence

Use an [unseen staff-prepared incident](../assessment/exam.md) for the individual final.
Students submit their diagnosis before seeing candidate repairs and defend their reasoning live to [demonstrate individual work](../constraints.md#con-013).
Keep designing a defect as a possible practice activity.
It exercises causal reasoning, but a rehearsed repair gives little evidence of how a student chooses an inspection when the cause is unknown.
A familiar application with a small documented change tests whether students can update their understanding without learning a new stack during the exam.
