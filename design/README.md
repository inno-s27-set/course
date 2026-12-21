# SET course design

[Lecture Polls](https://github.com/inno-s27-set/lecture-polls) is the proposed teaching application for SET.
See [what still needs checking](checks.md) before scheduling student sessions.
Start with the [target competencies](competencies/README.md) and [individual exam](assessment/exam.md).
Browse [engineering problems](problems/README.md) to see which exercises can help investigate each situation.
Browse the [week plans](weeks/README.md) for lecture and lab activities in the earlier sequence.
Trace [topic coverage by week](curriculum/topic-coverage.md) from individual items to activities and checks.
Review [planned tool exposure](curriculum/tools.md) in the Week 7 pilot.
See how the [worked example in Containers](topics/containers.md#worked-example) connects [concepts](concepts/README.md) and [principles](principles/README.md).
Browse the [topics](topics/README.md), [tools](tools/README.md) and [operations](operations/README.md) used in practice.
See which [capabilities](capabilities/README.md) the Week 3 [exercise](exercises/README.md) requires and how the [software](software/README.md) measures up.
See the [TA grading guide](assessment/grading.md) for practice judgments and calibration.
The [project decision](course-decisions/cdr/CDR-002.md) explains how the choice follows from the [course constraints](constraints.md) and [assumptions to verify](assumptions.md).

See [independent work in labs and exams](delivery/independent-work.md) for permitted help, example adaptations and the timed exercise for beginners.

## First investigation · Trace a changed vote

Ana and Ben both vote for A.
Ana switches to B.
Ask students to predict the result before they run the code.
Each student contributes only their latest choice, so A and B each receive one vote.

Start by counting votes in Python.
Once students have practised HTTP and SQL, use the [changed-vote exercise](https://github.com/inno-s27-set/lecture-polls/blob/main/docs/quality-requirements/QR-001.md) to check whether they can follow Ana’s request to the stored choice and explain the result without hints.
Check this ordinary behavior before introducing a fault.

## What belongs in the course repository

Publish the rationale, learning outcomes, rules, resources, report template, criteria and independent practice examples.
Keep unreleased exam and reassessment materials, solutions, variant assignments and specific defense prompts in the instructor submodule.
Keep student records in approved assessment systems.
Check public tasks, commits, generated files and archives for accidental disclosure.
The course works without the instructor checkout.
Authorized staff can run `git submodule update --init --checkout private` when needed.

## Earlier lab and assessment materials

[Debugging Gym](delivery/gym-requirements.md) remains an alternative.
Its submission-counting labs illustrate how to teach inspection, debugging and testing.
Their setup, timings and grading rules still need review before reuse with Lecture Polls.

- Review [which topic outcomes students should perform independently](curriculum/topic-outcomes.md) and the estimated practice time.
- Compare the [earlier teaching notes](curriculum/weeks.md), [scope review](curriculum/scope.md) and [competency catalogue](curriculum/competencies.html) with the current targets.
- Consult the [competency interview](design-handoff.md) for open questions about independent coding and the [earlier handoff](handoff.md) for assessment questions.
- Review the [grading baseline](assessment/assessment.md), [TA grading guide](assessment/grading.md) and [comparison of exam formats](course-decisions/cdr/CDR-008.md).
- See [delivery](delivery/) for lab operations, [topics](topics/) for worked examples and the [week 7 study](pilots/week7/) for workload estimates.

## Maintaining the design

- The [course design model](model.md) connects student practice to assessment through a changed-vote example.
- The [relationship reference](helpers/relationships.md) shows where to maintain each link and how to look it up in reverse.
- The [glossary](glossary.md) defines terms used across the design.
- [Course decision records](course-decisions/README.md) explain course choices and their tradeoffs.
- [Design helpers](helpers/README.md) list the inputs and commands for regenerating and checking the reviews.

### Where to record a change

| What changed? | Where to record it |
| --- | --- |
| A term or abbreviation needs clarification | Update the [glossary](glossary.md). Update the [model](model.md) when relationships change. |
| A subject needs its own scope and worked example | Add a [topic guide](topics/README.md#what-belongs-in-a-topic-guide). |
| Students use another client for the same action | Follow the [tool rules](tools/README.md#adding-a-record) and link the client to the existing operation. |
| Students perform a new reusable action with an observable result | Follow the [operation rules](operations/README.md#adding-a-record). Keep one-off instructions in the [exercise](exercises/README.md#adding-records). |
| Students make a distinct decision independently | Apply the [competency inclusion rules](competencies/README.md#when-to-add-a-competency) before creating a CMP record. |
| A change in software affects an exercise | [Review the required capabilities](software/README.md#review-a-software-change) and trace any gaps to the affected outcomes. |
