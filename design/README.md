# SET course design

Start with the [assumptions to verify](assumptions.md), the [course constraints](constraints.md), the [target competencies](curriculum/competencies.md), the [teaching project decision](course-decisions/cdr/CDR-002.md) and the [individual exam design](assessment/exam.md).
The detailed schedule, generated reviews and grading model still describe the earlier Debugging Gym proposal.

## What belongs in the course repository

Publish the rationale, learning outcomes, rules, resources, report template, criteria and independent practice examples.
Keep unreleased exam and reassessment materials, solutions, variant assignments and specific defense prompts in the instructor submodule.
Keep student records in approved assessment systems.
Check public tasks, commits, generated files and archives for accidental disclosure.
The course works without the instructor checkout.
Authorized staff can run `git submodule update --init --checkout private` when needed.

## Review the existing curriculum

Use the [scope review](curriculum/scope.md) to see what students investigate in each of the eleven sessions and how much time each activity takes.
Use the [teaching plan](curriculum/weeks.md) to prepare a session.
Open the [earlier competency catalogue](curriculum/competencies.html) locally in a browser to compare intended skills with the evidence collected.

Use the [competency interview](design-handoff.md) to review open questions about independent coding in labs.
The [earlier interview handoff](handoff.md) covers assessment rules and the week 7 pilot.

## Find materials by purpose

- [Curriculum](curriculum/) covers the [course design and teaching principles](curriculum/overview.md), schedule, outcomes and Software Project evidence.
- [Assessment](assessment/) contains the [grading and passing rules](assessment/assessment.md) and [earlier project brief](assessment/final.md).
- [Delivery](delivery/) covers collaboration, lab setup and reset, reference materials and Debugging Gym requirements.
- [Topics](topics/) contains engineering notes, worked examples and proposed checks.
- [Week 7 pilot](pilots/week7/) includes the [instructor guide](pilots/week7/week7.md), pilot data and workload simulation.
- [Course decision records](course-decisions/README.md) explain course choices and their tradeoffs.
- [Tools](tools/README.md) lists the inputs and commands for regenerating and checking the reviews.
