# SET course design

Start with [instructor findings](views/README.md) to decide what needs attention across weeks.
Use [curriculum intent](curriculum/README.md) to set targets and [weekly plans](plans/README.md) to teach them.
See [historical sources](external.md) for Software Project requirements, technology choices and Toolkit examples.
Consult [assessment policy](assessment/assessment.md) for passing rules and [student revision](../students/revision.md) for quiz preparation.

[Lecture Polls](course-decisions/cdr/evaluate-lecture-polls.md#teaching-project) is the proposed teaching application for SET.
See [what still needs checking](checks.md) before scheduling student sessions.
Compare the [target competencies](competencies/README.md) with the [individual exam](assessment/exam.md).
[Define and find engineering problems](helpers/README.md#define-a-problem) in the teaching materials that use them.
Follow the [proposed course schedule](views/schedule.md) to see how sessions build on earlier weeks.
Compare [student workload and staff capacity](views/workload.md) with the timetable, independent allowance and defense slots.
Check [weekly readiness](views/readiness.md) for missing design work, builds, instructor reviews and timed walkthroughs.
Open a week in the [teaching plans](plans/README.md) for its overview, [activities](plans/plan/PLAN-03/activities.md), [evidence](plans/plan/PLAN-03/evidence.md) and [implementation brief](plans/plan/PLAN-03/brief.md).
See the [editing guide](helpers/README.md#edit-a-teaching-plan) for lecture prompts, lab instructor guidance, delivery and assessment sources.
Use the [operation field reference](operations.md) to separate instructor demonstrations, student practice and assessment.
Record [what students should retain](model.md#what-students-should-retain) for concepts and principles.
Review [proposed SET proficiency expectations](curriculum/expectations.md), the [evidence review](competencies/evidence-review.md), [lab practice examples](curriculum/competency-practice.md) and [individual exam evidence](assessment/competency-evidence.md) by competency.
See the [knowledge pilot](curriculum/reviews/knowledge-pilot.md) for worked comparisons in Weeks 3, 4 and 7.
Compare [knowledge and indicator progression](views/progression.md) with course expectations and review gaps in practice and checks.
Trace [topic coverage by week](views/explorer.html) from individual items to activities and checks.
Check [what each assessment can establish about individual work](views/assessment.md).
Review [preparation before use](views/preparation.md) against [weekly plans](plans/README.md) and [weekly evidence](curriculum/reviews/README.md).
See the [weekly evidence comparison](curriculum/reviews/inventory.md#results-after-migration) for the changes to both reports.
Revisit [weekly material and actions](../students/revision.md) during quiz preparation.
See the [Week 7 pilot decisions](curriculum/week-7.md) for the scheduled exercises and remaining gaps.
Check [exercise prerequisites](views/preparation.md) against earlier teaching and sampled checks.
Use the [shared Nickel registry](helpers/README.md#shared-nickel-registry) to reference catalog records from lectures and labs.
Use the [competency catalogue](competencies/README.md) to see which tools each level requires.
Review [first tool exposure and reuse](views/tools.md) by week and trace each interface in the [explorer](views/explorer.html).
See how [data loss after redeployment](../wiki/examples/data-loss-after-redeployment.md) connects [concepts](../wiki/README.md#concepts) and [principles](../wiki/README.md#principles).
Browse the [topics](../wiki/README.md#topics) and [tools](../wiki/README.md#tools) used in practice.
Compare the [storage exercise requirements](plans/plan/PLAN-03/brief.md#exlab-03ex-03) with the [full pilot assessment](delivery/full-pilot.md).
See the [TA grading guide](assessment/grading.md) for the exam criteria students must demonstrate.
Staff-only judgments and calibration are kept in the instructor `assessment` submodule.
The [project decision](course-decisions/cdr/evaluate-lecture-polls.md) explains how the choice follows from the [course constraints](constraints/README.md) and [assumptions to verify](assumptions/README.md).

See [independent work in labs and exams](delivery/independent-work.md) for permitted help, example adaptations and the timed exercise for beginners.

## What belongs in the course repository

Publish the rationale, learning outcomes, rules, resources, report template, criteria and independent practice examples.
Make the [working source, fault changes and candidate repairs](course-decisions/cdr/release-changes-together.md) available to students.
Keep staff verdicts, marking notes, unreleased exam and reassessment prompts, variant assignments and specific defense prompts in the instructor submodule.
Keep student records in approved assessment systems.
Check public tasks, commits, generated files and archives for accidental disclosure.
Students can read the generated materials without private checkouts.
Instructors need the [private labs checkout](labs/lifecycle.md#instructor-checkout) to author and validate weekly plans and regenerate weekly reviews and exercise instructions.
Authorized staff can run `git submodule update --init --checkout -- assessment` when needed.
For private meeting notes, run `git submodule update --init --checkout -- meetings`.
See the [lab authoring guide](labs/README.md) for ownership and specifications and the [lab lifecycle](labs/lifecycle.md) for checkout, publication and teaching.

## Teaching and assessment materials

The TA workload study cannot establish timings for Lecture Polls.

- Rehearse how to [verify a release](delivery/verify-release.md), [trace a vote](delivery/trace-vote.md) and [evaluate evidence for a repair](delivery/evaluate-evidence.md).
- Review [competency expectations](curriculum/expectations.md) and [weekly progression](views/progression.md).
- Compare the [teaching notes](curriculum/scenarios.md), [schedule](views/schedule.md) and [competency catalogue](views/explorer.html) with the current targets.
- Check the [assumptions about incoming students](assumptions/asm/prior-tool-experience.md) when sizing [independent work](delivery/independent-work.md#what-students-change).
- Consult the [assessment handoff](handoff.md) for open assessment questions.
- Review the [grading baseline](assessment/assessment.md), [TA grading guide](assessment/grading.md) and decisions on [supervision](course-decisions/cdr/supervised-investigation.md) and the [written exam report](course-decisions/cdr/submit-exam-report.md).
- See [delivery](delivery/) for lab operations, [worked examples](../wiki/examples/README.md) for investigations and the [TA workload study](studies/ta-workload/README.md) for workload estimates.

### Topics and teaching plans

Write reusable explanations in a [wiki topic article](../wiki/CONTRIBUTING.md#writing-a-topic-article).
Its terms belong to the topic automatically.
Use `members` to include a term defined elsewhere.
Put short illustrations in the section’s `examples` array.
Give a [worked investigation](../wiki/CONTRIBUTING.md#writing-a-worked-investigation) its own page when readers should be able to find it independently.

Describe what students can do independently in the [competency records](competencies/README.md).
Maintain professional task mappings and evidence gaps in [competencies.ncl](curriculum/competencies.ncl).
Link each operation to the concepts and principles students use and the competency levels they practise.
Use the [offline explorer](views/explorer.html) to see where those links occur.
Record lab activities and checks in [lab specifications](labs/README.md#lab-owned-nickel-specifications) and grading rules in [assessment](assessment/assessment.md).
Only explicit teaching and check records establish [coverage](helpers/README.md#review-topic-coverage-by-week).
Topic membership and reading links alone establish none.

## Maintaining the design

- The [course design model](model.md) connects student practice to assessment through a changed-vote example.
- To [review an iteration](model.md#how-the-course-team-judges-an-iteration), record [past difficulties](pain-points/README.md), define the [threshold of success](threshold-of-success/README.md) and review [risks](risks/README.md).
- The [relationship reference](model.md#relationship-reference) shows where to maintain each link and how to look it up in reverse.
- The [glossary](glossary.md) defines terms used across the design.
- [Course decision records](course-decisions/README.md) explain course choices and their tradeoffs.
- [Design helpers](helpers/README.md) list the inputs and commands for regenerating and checking the reviews.

### Where to record a change

| What changed?                                            | Where to record it                                                                                                                                          |
| -------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A term or abbreviation needs clarification               | Update the [glossary](glossary.md). Update the [model](model.md) when relationships change.                                                                 |
| A new investigation needs a worked example               | Follow the [topic and teaching plan guidance](#topics-and-teaching-plans).                                                                                  |
| Students use another client for the same action          | Follow the [tool rules](helpers/README.md#edit-a-tool) and reference the exact level for that client’s procedure.                                           |
| Students perform an action within an activity            | Follow the [operation rules](helpers/README.md#activity-operations). Keep session instructions with the [activity](helpers/README.md#schedule-an-exercise). |
| A student task has a distinct goal and observable result | [Write an exercise for its lab](helpers/README.md#schedule-an-exercise) and schedule it in the lab plan.                                                    |
| Students make a distinct decision independently          | Apply the [competency inclusion rules](competencies/README.md#when-to-add-a-competency) before creating a CMP record.                                       |
| A lab implementation changes                             | [Review each affected exercise](helpers/README.md#schedule-an-exercise) and trace any gaps to the affected outcomes.                                        |
