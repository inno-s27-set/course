---
id: doc-20
title: Student and TA views of a lab
created_date: '2026-12-28T21:15:16Z'
labels:
  - labs
  - nickel
---
## Running a session

Share the public lab link and ask students to fork it. Students work independently on their VMs using the code and deployment instructions in the lab. Demonstrations happen in lectures. TAs answer questions, offer help where the exercise calls for it and, when a student's turn comes, ask them to perform the checkpoint task. They can ask follow-up questions to clarify the student's understanding.

Explain this routine once in the private labs repository's root README. TAs have no routine duties to provision software, check infrastructure before class, distribute extra materials, keep individual records or clean up after class. Students submit their own work.

## Two views from one source

Keep lab-specific teaching content in the private lab's Nickel sources. This refines the ownership described in doc-6 and doc-18. A TA should be able to run the session from the private labs checkout alone.

| Location | README.md | TA.md |
| --- | --- | --- |
| Lab root | The page students see when they open their fork, including setup, deployment and exercise links | Purpose, total time, ordered exercises with timings, checkpoint overview and links to the student and TA pages |
| Exercise directory | Student instructions, public prompts and applicable submission reminder | The same exercise in the same order with private help, expected results and checkpoint notes alongside it |

Generate both views from shared content. Preserve lab-specific setup and recovery instructions. Keep README.md as the default preview without private links. Use clearly labelled GitHub Markdown callouts for TA-only content. Commit the generated pages in the private lab. Stage only public material for release, excluding TA.md at every depth, private sources and private text embedded in public pages.

## What to write for an operation

Guidance helps someone approach the operation. Troubleshooting helps them recover when something goes wrong. Each has two independently optional audiences. Omit empty sections. Students can always ask questions.

| Position | Student view | Additional content in the TA view |
| --- | --- | --- |
| Before the attempt | `guidance.student` | `guidance.instructor` explains what to offer or leave for the student to discover |
| Attempt | Existing student instructions | Expected result from the operation |
| After the attempt | `troubleshooting.student` | `troubleshooting.instructor` describes signs of difficulty and a useful response |

For example, before inspecting a database mount, remind students that containers have their own filesystems. A TA can ask where the student expects the data to live before suggesting a command. If the container is missing, students can try `docker compose ps`. If they confuse the mount paths, the TA can ask which path is visible inside the container.

Keep the student wording attached to the right operation without copying the instructions into another field. Some expected operations describe a solution path. Keep that path private unless the student instructions explicitly teach it.

## Ending an exercise

Use the existing checkpoint and question order. Show the TA the public task, acceptable answers, hints, optional follow-up questions and the limits of what a successful attempt establishes. Use the course sampling procedure. A checkpoint does not by itself imply an autochecker submission.

End each autochecker-eligible exercise with a student reminder to submit, visible in both views. Derive eligibility from explicit assessment information. Omit the reminder when no autochecker submission applies.

## Retiring duplicate guidance

Review Labs 01–04 and 07 in `design/labs/instructor/`, the per-lab delivery and assessment guidance and existing activity support. Move useful interventions to the relevant operations and evidence limits to checkpoints. Keep genuine lab-wide exceptions with the lab. Drop repeated descriptions of activities, resources and timing. Keep release rehearsals, course policies, grading rules and curriculum analysis with their course owners.

Weekly plans can point to the generated guides. Preserve independent staff provisioning evidence for tool and readiness reports where currently tracked. Student tool use alone does not establish staff provision. Keep this reporting information out of the TA routine.
