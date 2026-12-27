---
id: doc-3
title: From competency progression to exercise requirements and instructor briefs
created_date: '2026-12-21T15:35:19Z'
updated_date: '2026-12-27T21:37:16Z'
labels:
  - curriculum
---
## Sequence

Use doc-5 and the Week 7 pilot decisions in `design/exercises/week-7.md` when reviewing these plans. TASK-107 through TASK-115 describe earlier design work. Check the current sources before using those examples. The course owns teaching requirements and support judgments. Each pinned lab owns its implementations, fixtures, checks and reset instructions. Teaching order implies no feature inheritance.

## Weekly procedure for the lab program and defense

1. Edit design/plans/plan/PLAN-NN/plan.ncl. Preserve the week and plan key. Review the problem, dependencies, competency targets and existing time budget.
2. Write outcomes with action, criterion and limit. For lab practice, schedule an EX belonging to this lab and budget the sum of its local activities once. Keep lecture, standalone work, routine time and assessment separate.
3. In each EX record prompts, supplied choices, decisions, support, teaching roles, tool selections and evidence. Link the actual exercise directory in the pinned lab or mark the EX as draft. Unscheduled proposals add no coverage. Keep grading rules unchanged.
4. Give each EX observable requirements and constraints. Describe the initial state, intervention, expected observations and reset. Keep direct lecture, standalone and assessment needs in software_need or explain no_software. Use software_requirements for shared setup and outline needs. Trace the generated brief.md to these sources and distinguish missing implementation from unverified support.

5. Check the tool and competency reports for lost evidence, unexpected first uses and assumptions. Run the validation below. Record missing preparation or build evidence explicitly.

## Validation for design changes

Follow design/AGENTS.md from the repository root. Run the commands below for shared inputs, including exercise, brief and readiness checks. Inspect changes to generated views alongside their sources. Review authored links and examples manually.

```sh
for name in exercises scope competencies tools briefs readiness
do
  python3 -B "design/helpers/render_${name}.py" || exit 1
  python3 -B "design/helpers/render_${name}.py" --check || exit 1
done
for name in plans exercises competencies tools briefs readiness workload
do
  python3 -B "design/helpers/test_${name}.py" || exit 1
done
git diff --check
```

## TASK-107 · Trace competency progression across the eleven weekly plans

Start with `design/curriculum/competencies.ncl`.

1. Use the CMP IDs from TASK-15. Enumerate active targets, their dependencies and expected performance. Join plan keys to outcomes, activities and check profiles in teaching order.
2. For each decision record who chooses the observation, predicts and explains it, which help is permitted and what changes in a later case. Show the planned path alongside gaps. Leave actual hints to delivery records.
3. Extend the competency review with week and source links. Walk CMP-012 from the supplied Week 3 lookup to Week 7 filters. Check later opportunities against real prompts before claiming transfer.
4. Test an unmapped week, a shared check and a passing API result with no evidence of student method in test_competencies.py.

## TASK-108 · Specify reusable exercises and scheduled student decisions

Start with `design/exercises/README.md`.

1. Compare design/model.md, glossary.md, helpers/relationships.md and the exercise guide. Keep the reusable starting situation, goal, decisions, result and variations in EX records. Keep local minutes, prompts and supplied choices in the EX.
2. Document when to split an activity because the decision, support, state or evidence changes. Keep one exercise across diagnosis and repair. Allow standalone demonstrations.
3. Apply the template to EX-001 and EX-006. Check each operation against its catalogue record and each requirement against the exercise and classify prerequisites separately.
4. Use a separate EX for another lab even when the goal is shared. Verify outgoing links and the design index.

## TASK-109 · Validate lecture and lab activities in weekly plans

Start with `design/helpers/plans.py`.

1. Inspect plans.py, render_scope.py and the workload reader. Introduce optional lecture activities with explicit actor and support. Keep existing lab IDs and summary inputs readable.
2. Represent decisions, supplied choices, expected observations and meaningful omissions. Use weekly operation_tools defaults and allow local choices where tools differ. Separate staff demonstrations from student practice.
3. Validate IDs, earlier prerequisites, outcomes, exercise links, item roles and legal tool options. Sum lecture and investigation minutes independently and count each activity once.
4. Render the details in the instructor guide. Exercise legacy summaries and invalid examples in test_plans.py, then check workload totals.

## TASK-110 · Complete the Week 7 changed-vote teaching pilot

Start with `design/plans/plan/PLAN-007/plan.ncl`.

1. Review PROB-003 against the actual opening prompt. Match inspect and join to EX-006 where justified. Compare EX-007 with the actual page investigation. Write a separate exercise for uncovered repair work if needed.
2. Map each W7 outcome to the decisions it leaves open and to a check with evidence and limits. Separate the unaided opening observation from subsequent guided work and record when help arrives.
3. Schedule modelling and student predictions about keys, history and grouping. Resolve tool choices from operation records and the actual instructions. Distinguish assumed operations from new practice.
4. Trace 3/0 to 2/0 to 1/1 in the replay and distinguish it from the proposed sequential repairs. Reconcile the two lab blocks, lecture, assessment profiles and generated guides.

## TASK-111 · Generate tool coverage and prerequisite warnings across weeks

Start with `design/helpers/render_tools.py`.

1. Replace the hard-coded count selection in render_tools.py with chronological traversal. Resolve check profiles within their own plan and keep unreviewed categories unknown.
2. Join explicit operation uses to legal selected tools. Preserve evidence links and distinguish staff provisioning, mention, demonstration, guided or independent use, assumed use, quiz and practical sampling.
3. Report first known use, confirmed reuse, single appearances and counts of new interfaces. Flag missing selections and missing prior practice separately from documented absence. Avoid an arbitrary overload threshold.
4. Add mixed-week fixtures to test_tools.py including repeated IDs, introduction without practice, unknown intervening weeks and explicitly empty lists. Regenerate tools.md.

## TASK-112 · Specify Week 7 fixtures, faults and observable software states

Start with `design/exercises/week-7.md`.

1. Identify fixtures, faults, states and transitions for each exercise. Separate lecture and grading cases from the lab replay.
2. For the unscheduled sequential repair proposal, seed polls 17 and 18, Ana and Ben. Specify the working switch, faulty snapshot, filter-only repair and full repair. Define reset and how to confirm the active revision before replay.
3. For each transition list preconditions, action, expected API tally, stored identities, relevant event or debugger observation and control result. Identify what staff hide and which environment supplies each capability.
4. Validate missing state IDs and impossible transitions. Trace keyed lookups and cross-poll isolation to concrete observations and flag any missing support without inventing test results.

## TASK-113 · Generate weekly software implementation briefs

Start with `design/exercises/README.md`.

1. Resolve scheduled EX records through shared helpers. Collect their local requirements and retain all contributing activity IDs. Review direct requirements from demonstrations, standalone work and evidence separately.
2. Render scope, exclusions, assumptions, constraints, visible interfaces, fixture setup, faults, transitions, reset and acceptance scenarios. Identify application versus environment responsibilities and unresolved engineering choices.
3. Keep marking notes private. Make source, fault changes and both repairs available. Link product requirements and tested revisions where available. Keep generated output separate from authored scope and the private manifest.
4. Document the generator and --check in design/AGENTS.md. Test repeated exercises, an unscheduled candidate, an incomplete week, dangling IDs, deterministic output and stale content.

## TASK-114 · Test the planning workflow against Week 3 persistence

Start with `design/plans/plan/PLAN-003/plan.ncl`.

1. Review PLAN-003 recover, compare and repair against EX-001. Retain the 15, 35 and 50 minute allocations. Capture lecture predictions and the distinction between a supplied probe and an independent diagnosis.
2. Specify service recovery, a write to /data with the volume at /backup, restart, replacement and a corrected mount. Include a new vote after repair and a different empty volume as the changed case.
3. Check container IDs, uptime, mount source and destination and the same vote locally and on staging. Distinguish absence from failed access. Keep the database interface hidden.
4. Compare both generated briefs and tool reports. Remove any assumptions that an exercise needs HTTP, SQL, a particular number of faults or a runnable build to be described.

## TASK-115 · Report planning completeness and rehearsal evidence by week

Start with `design/helpers/render_scope.py`.

1. Document five review levels and their evidence in the plan guide. Keep editorial status, implementation availability and verified capability support independent.
2. Compute missing fields and unresolved links by level. Require a human judgment for decision quality and evidence sufficiency. Show unknown, inapplicable and reviewed absence separately.
3. For rehearsal capture exact build, environment, plan revision, measured time, observed capability results and deviations. Invalidate affected claims when inputs change.
4. Test summaries, omitted tools, incomplete state coverage and stale build evidence. Review Weeks 3 and 7 side by side and adjust the authoring guide before rollout.

## TASK-116 · Rehearse the Week 7 brief against a pinned private build

Start with `design/delivery/lab-lifecycle.md`.

1. Give the Week 7 brief to an implementer and record assumptions needed beyond it. Translate accepted behavior into private product requirements under CDR-009 and reuse the pinning workflow from TASK-101.
2. Rehearse the working trace, read-only replay and independent candidate functions in the pinned lab. Check both polls and repeat from a clean reset. Record missing grading fixtures and deployment checks separately.
3. Time the two investigations on intended platforms and log support. Keep proposed deployment and telemetry waits separate from the scheduled activities.

4. Compare results with the brief and record the tested SHA and environment. Correct discrepancies at their source and repeat affected probes. Keep the rehearsal distinct from evidence of student independence.

## TASK-117 · Run the Lab 1 Python tally and diagnose startup failures

Start with `design/plans/plan/PLAN-001/plan.ncl`.

1. Review PLAN-001 and its instructor brief against the progression report. Start from a fresh checkout and identify the active shell, interpreter and tally command. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Compare a working tally with a changed vote and record what each student runs locally. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Separate setup time and recovery from Python practice. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Check the setup budget against CDR-004 and record individual recovery separately from successful group setup.

## TASK-118 · Trace the Lab 2 merge through CI to the serving revision

Start with `design/plans/plan/PLAN-002/plan.ncl`.

1. Review PLAN-002 and its instructor brief against the progression report. Trace two poll links through the merge, deployment and external response. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Contrast a stale deployment with the corrected revision using both links. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Separate repository evidence from running build identity. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Verify that a merge alone leaves deployment unresolved. Require observations for both URLs.

## TASK-259 · Explain Lab 3 vote persistence across container replacement

Use the existing pilot as the starting point. Apply the Lab 3 requirements in doc-16 and check the local snapshot against the updated brief.

## TASK-119 · Locate the Lab 4 reachability failure from laptop and VM

Start with `design/plans/plan/PLAN-004/plan.ncl`.

1. Review PLAN-004 and its instructor brief against the progression report. Preserve the on-VM success and laptop failure and isolate the failed hop. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Verify the declared route and a fresh external request with a matching event. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Keep running identity unknown when the identifier is absent. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Reuse EX-002 and test the missing-build-ID case against the generated brief.

## TASK-120 · Correlate Lab 5 browser requests with authorization events

Start with `design/plans/plan/PLAN-005/plan.ncl`.

1. Review PLAN-005 and its instructor brief against the progression report. Prepare owner, non-owner and missing-session cases against the same poll. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Compare the contract, response and resulting poll state after each request. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Change the request and ask students to justify the distinction without supplying the diagnosis. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Replay the same operation with the three identities and check that the control state remains unchanged after rejection.

## TASK-121 · Connect Lab 6 debugger decisions to structured logs

Start with `design/plans/plan/PLAN-006/plan.ncl`.

1. Review PLAN-006 and its instructor brief against the progression report. Contrast two vote-change requests and identify the branch that selects the status. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Capture the paused input, caller and deciding value on the second request. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Distinguish a supplied breakpoint from independent navigation. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Check the guide against the formative debugger policy and confirm the report does not infer debugger use from tests.

## TASK-260 · Trace the Lab 7 vote through Compose and PostgreSQL

Use the existing pilot as the starting point. Apply the Lab 7 requirements in doc-16 and check the local snapshot against the updated brief.

## TASK-262 · Verify Lab 8 regressions and interpret service metrics

Start with `design/plans/plan/PLAN-008/plan.ncl`.

1. Review PLAN-008 and its instructor brief against the progression report. Pair a passing weak test with an input that exposes the untested behavior. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Record which checks ran and what evidence each layer contributes. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Use an unfamiliar run to elicit a bounded claim and counterexample. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Compare a weak green run with a discriminating regression case. Check that CI infrastructure does not imply direct student use.

## TASK-263 · Investigate Lab 9 timeouts with logs, metrics and traces

Start with `design/plans/plan/PLAN-009/plan.ncl`.

1. Review PLAN-009 and its instructor brief against the progression report. Define the workload, timing boundary and expected service behavior. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Correlate a fresh request and distinguish repeated events from distinct failed attempts. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Include failures in the verdict and retain the raw observations. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Recalculate the verdict from raw attempts and check that duplicate events do not inflate the denominator.

## TASK-264 · Diagnose a Lab 10 fault across boundaries and defend a repair

Start with `design/plans/plan/PLAN-010/plan.ncl`.

1. Review PLAN-010 and its instructor brief against the progression report. Make source, fault changes and both repairs visible and trace observations across a boundary. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Restore the same starting state for each candidate patch and test a distinguishing input. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Verify the chosen repair on original and comparison cases under exam support rules. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Review against assessment/exam.md and TASK-95. Keep the actual supervised pilot separate from this planning task.

## TASK-125 · Detail Week 11 frozen submission defense and its software brief

Start with `design/plans/plan/PLAN-011/plan.ncl`.

1. Review PLAN-011 and its instructor brief against the progression report. Identify the frozen submission and verify a clean replay with a recovery path. Identify the decisions supplied and the ones students must make.
2. Use the weekly procedure above. Elicit predictions about both repairs before laptop access and observe one check. Define the initial fixture, intervention, reset and observations needed to distinguish competing explanations.
3. Record interpretation of the next possible results within the defense timetable. Map the prompt to a bounded criterion and identify what a passing result leaves unobserved.
4. Verify no lecture minutes are introduced. Compare replay and timing requirements with TASK-96 and TASK-97 without duplicating their trials.

## TASK-126 · Review progression and software scope after all eleven plans are detailed

Start with `design/curriculum/scope.md`.

1. Regenerate all views from a clean set of authored inputs. Walk each CMP through its first introduction, practice, changed case and available individual evidence.
2. Review tool introduction counts and repeated assumptions against earlier practice. Inspect weeks with clustered new interfaces and justify or redistribute the work within the time budgets.
3. Trace each software requirement to a scheduled EX, lecture, standalone activity, shared setup or assessment and check its implementation evidence. Remove unused scope, identify hidden dependencies and retain explicit unknowns for unverified builds.
4. Resolve inconsistencies at their sources, rerun validation and record remaining decisions with source links and impact. Check that the report does not turn sampled checks into universal evidence.
