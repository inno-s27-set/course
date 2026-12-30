---
id: doc-29
title: Student handbook, FAQ and offline Svelte explorer
created_date: '2026-12-30T21:50:06Z'
updated_date: '2026-12-30T21:53:19Z'
labels:
  - students
  - student-views
  - curriculum
---
## Start with the student's question

A student who missed Week 3 needs to find the relevant exercise, see what to practise and check whether they are ready to continue. A student whose partner is absent needs the replacement review procedure immediately. Both should be able to start at the [course README](../../README.md) and get an answer on GitHub without understanding the teaching plans, downloading an app or checking out private repositories.

Give students a top-level `students/` directory. Organize recurring decisions in a handbook, short questions in a FAQ and cross-week lookups in generated Markdown and a Svelte explorer. Keep the [wiki](../../wiki/README.md) for technical explanations and troubleshooting. Keep runnable instructions, checkpoints and report templates in the released lab. Instructors retain the [design reviews](../../design/views/README.md) and the reasons behind the course.

## Quick answers and navigation

Put a visible student entry alongside the instructor entry in the root README. In `students/README.md` lead with **Start here**, **Find my week**, **Get unstuck**, **Submit work** and **Prepare for assessment**. Link the FAQ prominently. Use the same familiar labels in weekly guides and the explorer. Keep paths usable from a phone during a lab.

Make `students/faq.md` a short, searchable index of questions grouped by situation. Use student wording, a one-sentence answer or first action and a descriptive link to the precise heading or resource. A link to the top of a long policy page still leaves the student searching. Put changing numbers, exceptions and full instructions in the guide that owns them. Use stable anchors and link back from the relevant guide when another question often follows.

| Question | First action and destination |
| --- | --- |
| My development shell works in one terminal only. What should I check? | Compare how the shells were opened. Link to the [devShell guide](../../wiki/devshell.md) and the Week 1 readiness check. |
| My partner is absent. Can someone else review my change? | Go straight to the replacement reviewer procedure in the labs guide. |
| Can I use AI, ask a TA or read a supplied patch? | Find the relevant activity in the help and independence table. |
| I pushed another change. Do I need another approval? | Compare the changed files with the report-only exception in the review rules. |
| Did I submit the right revision? What if the checker is down? | Link separately to submission confirmation and outage instructions. |
| I missed a week. What should I catch up on? | Choose the week, follow the earlier skills and try its self-check. Keep attendance and missed assessment procedures easy to find separately. |
| What do I revise for the quiz at the start of session 4? | Open Week 3 revision and its earlier-week links. Explain the session numbering once in the quiz guide. |
| I passed the automated checks. Can I explain the repair? | Try a changed case in independent practice, then compare the defense criteria. |
| Where can I see my marks and deadlines? | Go to the official course system. Keep personal results out of the repository. |

These are candidate questions. Use recurring student questions and failed lookups to refine the list. Leave command and error catalogues in the wiki. Keep unreleased assessment material, personal cases and staff-only advice out of every answer.

## Handbook and ownership

Paths in the following tables are relative to `students/`. Keep one authoritative statement of each rule. When moving a confirmed student instruction, link to it from the staff procedure. If a shared policy record already owns a value, render or link to that value. Keep policy experiments, teaching rationale and calibration in design. The [grading baseline](../../design/assessment/assessment.md#grading-baseline-for-the-individual-exam) and [proficiency expectations](../../design/curriculum/expectations.md) contain proposals. Clearly separate unresolved decisions from confirmed obligations. This project does not settle them.

| Destination | Student need | What to move, adapt or link |
| --- | --- | --- |
| `course.md` | Why SET matters in Software Project and what I will investigate | Introduce the course through one concrete engineering decision. Draw on the [syllabus](../../syllabus.md) and current teaching application status. |
| `setup.md` | What to try before Week 1, how to verify readiness and what to bring if blocked | Extract the [preparation checklist](../../design/plans/plan/PLAN-01/setup.md) and student parts of [environment responsibilities](../../design/delivery/lab-lifecycle.md). Use Week 1 wording even if the Lab 0 label changes. Keep staff timings and provisioning in design. |
| `labs.md` and `independent-work.md` | How to work in a pair, use my own fork, request help, handle absence and demonstrate my own work | Separate the student routines from [collaboration](../../design/delivery/collaboration.md) and [permitted assistance](../../design/delivery/independent-work.md). Keep instructor walkthroughs, evidence mappings and timed trials in design. |
| `submissions.md` and `assessment.md` | What counts as submitted, how reviews and reports count, when to attend, what counts toward a pass and what happens after a missed component | Extract confirmed rules from [assessment](../../design/assessment/assessment.md). Link to official dates and grades in Moodle. Keep proposed interfaces, verification logic, staffing and appeals decisions under review with their owners. |
| `quizzes.md` and `revision.md` | What a quiz looks like and what to revisit before the next session | Adapt the [public practice question](../../design/assessment/assessment.md#practice-example-for-session-8). Move the generated [weekly revision](../../design/revision.md) by changing its renderer and consumers. Preserve scope, earlier weeks and the preparation budget. |
| `exam.md` | What to submit and what I must explain in person | Move the student portions of the [investigation and defense](../../design/assessment/exam.md) and approved public criteria from the [grading guide](../../design/assessment/grading.md). Leave capacity sheets, proposed minimums and marker calibration with staff. |
| `practice.md` | Can I repeat this independently when the input changes? | Adapt selected [practice ideas](../../design/curriculum/competency-practice.md) and public defense examples into self-checks. Link [worked investigations](../../wiki/examples/README.md). Give the learner a chance to predict before revealing an explanation. |

Preserve important inbound links and fragments, including generated navigation and links from pinned repositories. Update the owners, regeneration instructions and checks with each move. Avoid a second maintained copy at an old path. A short redirect link is useful where an existing consumer cannot move immediately.

## Generated student views

Use `views/README.md` to choose a view by question. A reader should be able to go from a week to a skill or term and back to a concrete exercise. Derive the answers from the same records as the [instructor views](../../design/views/README.md). Translate IDs and internal classifications into plain language. Link to the published lab and Moodle materials when available. Show unavailable resources honestly. A private source path is never the student's next step.

| View | Question | Useful answer |
| --- | --- | --- |
| `schedule.md` | What is coming up? | One compact row for each of the eleven weeks, with the problem, session type, preparation, deliverables, quiz timing and a link to the week. Point to official dates separately. |
| `views/weeks.md` | How do I prepare or catch up? | For each week give earlier skills, the investigation, what to try, what to explain independently, revision and public resources. Include Week 1 setup and the transition from investigation to defense. |
| `views/skills.md` | What should I be able to do? | Observable actions, evidence of a successful attempt, opportunities to practise with help and independently, and links to public assessment criteria where applicable. |
| `views/knowledge.md` | Do I have to recognize, recall, explain or apply this? | Describe each adopted expectation with a concrete action and link to the definition and relevant weeks. Separate learning goals from pass requirements. |
| `views/topics.md` | Where did we cover this topic? | Connect wiki topics to the relevant material, practice and revision. Membership alone says nothing about teaching or assessment. |
| `views/tools.md` | Which operations will I need, and where can I try them again? | Find a tool by name and see setup, demonstration, student use and later reuse. Link to the exact procedure or reference where available. |
| `views/workload.md` | How much time should I allow? | Show scheduled time, exercise estimates where available and independent preparation separately. Count shared routines once and distinguish estimates from limits and unknowns. |

A scheduled opportunity cannot establish attendance or mastery. A demonstration does not establish independent practice. Distinguish incomplete plans from confirmed absence. Keep unapproved targets and unverified dates out of student obligations. Use existing review results from TASK-192 and TASK-221 as they become available.

### Worked example — Week 3

A vote survives restart but disappears after replacement. Before looking up the explanation, predict what happens if the new container uses a different volume at the same path. What evidence would distinguish missing data from a failed read? Compare container identities, the mount source and a lookup for the same poll and voter. Then try the [greenhouse example](../../wiki/examples/data-loss-after-redeployment.md) and explain what would change if the old volume were reused.

The week should lead to [storage](../../wiki/containers/storage.md), a public practice opportunity and revision for the quiz in session 4. A search for “named volume” should lead back to the same week and actions. This example illustrates navigation and reasoning. It makes no promise about a particular quiz item.

## Offline explorer in Svelte and TypeScript

Build `views/explorer.html` as a self-contained student entry point using the existing [Svelte and TypeScript tooling](../../design/helpers/explorer/) and [export infrastructure](../../design/helpers/export_explorer.py) from doc-25. Reuse search, navigation, data validation and build components where useful. Keep the instructor explorer available for curriculum review.

- Start by **week**, **topic**, **skill** or **tool**. Search ordinary words and titles, narrow by week or activity, follow links in both directions and return to the previous results without losing the query. Explain empty results and make filters easy to clear.
- Show what to learn, where to try it, what to revisit and an appropriate public reference. Make the help, FAQ and Markdown routes discoverable. Avoid staff review queues, grading predictions and inferred personal progress.
- Share facts with Markdown through a typed, versioned export restricted to student fields and public destinations. Check the embedded payload itself, including fields hidden by the interface. Exclude private prompts, answers, TA guidance, unpublished variants, personal records and private repository links.
- A downloaded copy supports keyboard operation, small screens, search, filtering and navigation with the network disabled. State which linked resources require a checkout or network access. No account, server or local build is required to explore the snapshot.

## How we will check the result

Try first setup, a missing partner, a corrected submission, a missed week, revision for session 4 and a changed-case defense starting from the root README. Record the actual destinations and fix dead ends. Test the recurring questions with JavaScript disabled. Repeat cross-week searches in the offline explorer and compare the results with Markdown. Check all eleven weeks, incomplete records, generated output drift, links and fragments, public visibility and the existing instructor experience.

The handbook and Markdown views can ship independently of the explorer. Related work includes doc-20 on lab publication, doc-25 on instructor views, TASK-165 on canonical wiki terms and TASK-230 on assessment criterion identity. Keep official grades, personal feedback, live assessment delivery, lab implementation and decisions about grading outside this work.

## Tracked work

[TASK-324](../tasks/task-324%20-%20Give-students-a-handbook-FAQ-and-offline-Svelte-explorer.md) tracks the complete student experience. Each task links back here and contains its own acceptance criteria. Start with the student entry point. The FAQ can link to existing public guidance while the handbook takes shape. Update those links as each student section moves.

| Task | Outcome | Acceptance check | Depends on |
| --- | --- | --- | --- |
| [TASK-324.1](../tasks/task-324.1%20-%20Open-the-student-handbook-from-the-course-README.md) | Open the student handbook from the course README | Reach current materials and help from the root README without private access. | — |
| [TASK-324.2](../tasks/task-324.2%20-%20Answer-common-student-questions-through-a-short-linked-FAQ.md) | Answer common student questions through a short linked FAQ | Find the next action and owning section using the words a student would search for. | TASK-324.1 |
| [TASK-324.3](../tasks/task-324.3%20-%20Publish-a-Week-1-setup-and-recovery-checklist.md) | Publish a Week 1 setup and recovery checklist | Verify local readiness or bring the first unresolved error safely. | TASK-324.1 |
| [TASK-324.4](../tasks/task-324.4%20-%20Explain-pair-work-practical-checks-and-permitted-help.md) | Explain pair work, practical checks and permitted help | Find the right help and review rules for each activity. | TASK-324.1 |
| [TASK-324.5](../tasks/task-324.5%20-%20Guide-students-through-lab-submission-corrections-and-outages.md) | Guide students through lab submission, corrections and outages | Identify what counts after a correction, failed check or outage. | TASK-324.4 |
| [TASK-324.6](../tasks/task-324.6%20-%20Make-confirmed-assessment-and-passing-rules-easy-to-find.md) | Make confirmed assessment and passing rules easy to find | Separate confirmed requirements from scenarios and find official results. | TASK-324.1 |
| [TASK-324.7](../tasks/task-324.7%20-%20Move-generated-revision-and-public-quiz-practice-into-the-handbook.md) | Move generated revision and public quiz practice into the handbook | Reach the right revision week and preserve all nine quiz scopes. | TASK-324.1 |
| [TASK-324.8](../tasks/task-324.8%20-%20Separate-the-student-investigation-and-defense-guide-from-staff-procedures.md) | Separate the student investigation and defense guide from staff procedures | Understand what stays frozen and what to demonstrate live. | TASK-324.4, TASK-324.6 |
| [TASK-324.9](../tasks/task-324.9%20-%20Give-students-changed-cases-for-independent-practice.md) | Give students changed cases for independent practice | Make a prediction and choose evidence before reading the explanation. | TASK-324.1 |
| [TASK-324.10](../tasks/task-324.10%20-%20Generate-an-eleven-week-roadmap-and-catch-up-guide.md) | Generate an eleven-week roadmap and catch-up guide | Navigate all eleven weeks, including catch-up and assessment transitions. | TASK-324.1 |
| [TASK-324.11](../tasks/task-324.11%20-%20Show-expected-skills-and-knowledge-with-evidence-students-can-try.md) | Show expected skills and knowledge with evidence students can try | Distinguish learning goals, guided attempts, independent practice and pass requirements. | TASK-324.10 |
| [TASK-324.12](../tasks/task-324.12%20-%20Find-topics-and-tool-operations-across-weeks.md) | Find topics and tool operations across weeks | Trace terms and tool operations to the wiki and relevant weeks. | TASK-324.10 |
| [TASK-324.13](../tasks/task-324.13%20-%20Show-weekly-time-commitments-and-exercise-estimates.md) | Show weekly time commitments and exercise estimates | Reconcile estimates and independent work without counting shared time twice. | TASK-324.10 |
| [TASK-324.14](../tasks/task-324.14%20-%20Export-a-typed-public-dataset-for-the-student-explorer.md) | Export a typed public dataset for the student explorer | Keep Markdown and typed data consistent and exclude private fields. | TASK-324.11, TASK-324.12 |
| [TASK-324.15](../tasks/task-324.15%20-%20Build-an-offline-student-explorer-with-Svelte-and-TypeScript.md) | Build an offline student explorer with Svelte and TypeScript | Find and revisit practice offline by keyboard and on small screens. | TASK-324.14 |
| [TASK-324.16](../tasks/task-324.16%20-%20Verify-student-routes-migrated-links-and-safe-publication.md) | Verify student routes, migrated links and safe publication | Verify real navigation paths, moved anchors, regeneration, offline use and public content. | TASK-324.2, TASK-324.3, TASK-324.5, TASK-324.7, TASK-324.8, TASK-324.9, TASK-324.13, TASK-324.15 |
