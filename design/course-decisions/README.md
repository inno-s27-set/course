# Course decision records

Record uncertain premises and how to check them in [SET assumptions](../assumptions/README.md).
Record given limits and link derived constraints to their premises in [SET constraints](../constraints/README.md).
Use a course decision record (CDR) to explain which option we chose, what it costs and when to reconsider it.

<!-- Course-Decisions -->

<!--
This index is generated. Do not edit it directly.
Edit design/course-decisions/cdr/*.ncl or their imports instead.
Regenerate with render_decision_records.py.
-->

## Active decisions

| CDR                                                                       | Course decision                                                   | Status                                      |
| ------------------------------------------------------------------------- | ----------------------------------------------------------------- | ------------------------------------------- |
| [CDR:allocate-lab-time](cdr/allocate-lab-time.md)                         | Reserve most of lab 1 for setup and recovery                      | Provisional schedule                        |
| [CDR:allow-checker-retries](cdr/allow-checker-retries.md)                 | Allow retries and keep the best score from one lab attempt        | Current practice lab policy                 |
| [CDR:assess-concepts-on-paper](cdr/assess-concepts-on-paper.md)           | Test conceptual reasoning with closed-book paper quizzes          | Current quiz format                         |
| [CDR:combine-assessments](cdr/combine-assessments.md)                     | Require both component minimums and an overall pass               | Provisional grading model                   |
| [CDR:deploy-from-source](cdr/deploy-from-source.md)                       | Deploy to staging from source over SSH                            | Accepted for practice labs                  |
| [CDR:design-investigations](cdr/design-investigations.md)                 | Reduce guidance as students practise each operation               | Current lab design                          |
| [CDR:discard-staging-state](cdr/discard-staging-state.md)                 | Treat staging data as disposable after confirming the result      | Current VM lifecycle                        |
| [CDR:evaluate-lecture-polls](cdr/evaluate-lecture-polls.md)               | Evaluate Lecture Polls as the teaching application                | Application suitability under evaluation    |
| [CDR:evaluate-supplied-repairs](cdr/evaluate-supplied-repairs.md)         | Prioritize diagnosis and evaluation of supplied repairs           | Current exam direction                      |
| [CDR:fit-practice-in-class](cdr/fit-practice-in-class.md)                 | Size required practice to fit the lab session                     | Current planning target                     |
| [CDR:grade-lab-results](cdr/grade-lab-results.md)                         | Score technical results and report completeness in practice labs  | Peer and CI credit unresolved               |
| [CDR:isolate-exercises](cdr/isolate-exercises.md)                         | Let students start each exercise independently                    | Current lab design                          |
| [CDR:keep-labs-self-contained](cdr/keep-labs-self-contained.md)           | Keep each lab’s student files in its own directory                | Accepted                                    |
| [CDR:live-defense](cdr/live-defense.md)                                   | Check individual reasoning in a live defense                      | Current exam direction, capacity unverified |
| [CDR:maintain-course-documentation](cdr/maintain-course-documentation.md) | Have staff maintain the requirements and architecture records     | Current teaching scope                      |
| [CDR:pin-lab-dependencies](cdr/pin-lab-dependencies.md)                   | Pin dependencies for each lab release                             | Current release practice                    |
| [CDR:prepare-for-swp](cdr/prepare-for-swp.md)                             | Teach every student to investigate a familiar system              | Current teaching scope                      |
| [CDR:private-labs-repository](cdr/private-labs-repository.md)             | Keep all lab sources in one private repository                    | Accepted                                    |
| [CDR:private-lectures-repository](cdr/private-lectures-repository.md)     | Keep lecture sources in one private repository                    | Accepted                                    |
| [CDR:release-changes-together](cdr/release-changes-together.md)           | Make working source, fault changes and repairs available together | Labs and exam                               |
| [CDR:release-lecture-pdfs](cdr/release-lecture-pdfs.md)                   | Publish each student PDF after its lecture                        | Accepted                                    |
| [CDR:require-checkpoint-defenses](cdr/require-checkpoint-defenses.md)     | Require two practical demonstrations without scoring answers      | Current lab pass requirement                |
| [CDR:review-in-pairs](cdr/review-in-pairs.md)                             | Require students to author and review pull requests               | Review frequency unresolved                 |
| [CDR:schedule-opening-quizzes](cdr/schedule-opening-quizzes.md)           | Keep the opening quiz in lab 10                                   | Provisional schedule                        |
| [CDR:staff-prepared-incident](cdr/staff-prepared-incident.md)             | Use a staff-prepared incident even when the cause is known        | Revised exam direction                      |
| [CDR:submit-exam-report](cdr/submit-exam-report.md)                       | Collect a short written report with the applied repair            | Current exam direction                      |
| [CDR:supervised-investigation](cdr/supervised-investigation.md)           | Conduct the investigation during a supervised lab                 | Current exam direction, timing unverified   |
| [CDR:supply-lab-checks](cdr/supply-lab-checks.md)                         | Have students adapt working checks supplied by staff              | Current lab design                          |
| [CDR:support-laptop-setup](cdr/support-laptop-setup.md)                   | Offer a Nix development shell on student laptops                  | Shell requirement unresolved                |
| [CDR:support-windows-users](cdr/support-windows-users.md)                 | Recommend native Linux and allow WSL on Windows laptops           | Current platform guidance                   |
| [CDR:teach-through-problems](cdr/teach-through-problems.md)               | Teach concepts through tutorials and lab problems                 | Current teaching approach                   |
| [CDR:use-http-on-staging](cdr/use-http-on-staging.md)                     | Use HTTP for disposable staging exercises                         | Practice labs using Caddy                   |
| [CDR:use-practice-forks](cdr/use-practice-forks.md)                       | Give each student a fresh fork for each practice lab              | Current practice labs                       |
| [CDR:verify-deployed-work](cdr/verify-deployed-work.md)                   | Check the running deployment against the submitted configuration  | Practice labs using staging                 |

## Inactive decisions

| CDR                                                               | Course decision                         | Status                                    |
| ----------------------------------------------------------------- | --------------------------------------- | ----------------------------------------- |
| [CDR:independent-lab-histories](cdr/independent-lab-histories.md) | Prepare labs with independent histories | Superseded by CDR:private-labs-repository |

<!-- End course-decisions -->

## When to write or split a record

Start with a question whose answer materially affects learning, assessment, workload or delivery.
If the answer follows directly from a given limit, link to the constraint.
Keep procedures, examples and provisional figures in the relevant course guide unless they embody a choice worth explaining.

When a draft answers several questions, ask three more.

1. Could we reverse one choice while keeping the other?
2. Would we compare different alternatives or use different criteria?
3. Could evidence lead us to accept or replace one choice while the other remains open?

Split the record when all three answers are yes and each choice matters on its own.
For example, we can keep supplying patches while delaying their release.
[Whether to supply them](cdr/evaluate-supplied-repairs.md) depends on what we want to assess.
[When to release them](cdr/release-changes-together.md) depends on how much they reveal and the cost of a second submission.
A change to a deployment command rarely warrants a separate CDR.

Explain each choice in one record.
When a decision depends on another, link to that record and explain only the consequence for this choice.
Keep the alternatives, status and reasons to reconsider a choice together in its own record.
When splitting a record, keep its ID for the original question and point incoming links at the record that now answers them.

## How to write and review a record

Use the chosen action as the title.
State the status and give the decision or review date when known.
Combine sections when a short paragraph answers several questions.

| Section      | What should a reader be able to explain?                                                         |
| ------------ | ------------------------------------------------------------------------------------------------ |
| Context      | What problem needs a decision? Which linked constraints, assumptions or observations matter?     |
| Alternatives | How do credible options compare against the same criteria?                                       |
| Decision     | Which criterion tipped the balance and why?                                                      |
| Consequences | Who benefits, what does it cost and what remains uncertain? Which course materials depend on it? |
| Revisit when | What observable result would change the choice? Where will we check it?                          |

Link the [pain points](../pain-points/README.md) that motivated the choice, the [goals](../threshold-of-success/README.md) it advances and the [risks](../risks/README.md) it addresses where applicable.
Identify the affected plans, delivery procedures and assessment rules.
Distinguish a proposed comparison from alternatives actually considered.
Link to changing procedures and pilot results so the reasoning remains useful when details change.
Ask a student to explain one cost and compare the options using a supplied criterion.
If they need the author's help, revise the record.
Students need no ADR writing assignment.

## Maintaining the records

Edit [one Nickel source per decision](../helpers/README.md#edit-a-course-decision) and regenerate the pages and tables.
Set `active = false` to move a record to the inactive decisions table.
When replacing a decision, keep the previous record, mark it inactive, identify its successor in the status and link to the successor in the introduction.

Keep product architecture decision records (ADRs) in the respective product repository.
When a course decision affects a product, link to the relevant ADR by ID and include its revision in the lab release.
