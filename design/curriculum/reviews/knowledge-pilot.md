# Knowledge pilot for Weeks 3, 4 and 7

Keep the four [knowledge actions](../../model.md#what-students-should-retain) for the next review.
The eleven targets in [knowledge.ncl](../knowledge.ncl) are proposals for discussion.
The team has yet to decide whether conservation of the total deserves a separate target.
No grading rule or proficiency threshold changes.

Read the [comparison](../../views/progression.md#knowledge) alongside the [scheduled occurrences](../../views/progression.md#direct-occurrences-by-week).
An exact match means that a task invites the action.
It says nothing about a student's success or the help they received.
An activity summary can still say unknown where a specific operation supplies the action.
Count the operation once.
Gaps refer only to direct mappings, including the checks represented in these plans.

## Worked example — Week 3, changing the mounted volume

In [the storage lab](../../plans/plan/PLAN-03/evidence.md#operations-and-tools), Ada saves B in poll 32.
In `save-locally-and-replace`, the destination stays at `/data`.
Mounting `records`, empty `spare` and then `records` gives B, no vote and B.
The middle lookup succeeds.
It cannot establish that the first volume was deleted.

The guided prediction applies the reuse rule.
The proposed [mount-demo](../../plans/plan/PLAN-03/evidence.md#assessment-coverage) asks for that prediction before hints and an explanation using source and destination.
Staff supply the inspection command.
The check matches Explain for the named volume and reuse, and adds Apply beyond the proposed reuse target.
The lecture's `compare-lookups` and the local switch already practise Apply.
Neither explicitly asks the student to explain reuse.
Check whether students give that reason during the staging repeat before treating missing Explain practice as a teaching gap.

**Retain** Apply for the writable layer and Apply and Explain for restart.
The lecture asks which writes survive and why a restart can preserve both.
Retain Recognize and Explain for named volumes.
Identifying the live mount and explaining retention serve different purposes, and the demonstration does not separately test recognition.
**Revise** the reuse proposal to include Apply if predicting visibility is a course goal.
Keep the current Explain proposal visible until that decision.

## Worked example — Week 4, explaining a failed connection

In [the network probes](../../plans/plan/PLAN-04/evidence.md#operations-and-tools), `request-loopback` supplies a host-labelled command and a known poll ID.
A correct response alone leaves the student's understanding of loopback unknown.
In `predict-and-try-assigned-ip` students predict the outcome from the VM and laptop.
In `explain-destinations` they use the binding to account for both failures before HTTP.
Port 8080 accepts VM loopback traffic only, so neither direct request to the assigned IP can use that publication.

The guided [route-demo](../../plans/plan/PLAN-04/evidence.md#assessment-coverage) asks whose loopback the SSH shell uses.
This samples recognition with the diagram.
If the VM reaches its assigned IP and only the laptop fails, a loopback-only binding no longer explains both observations.
Applying the rule to reject that cause leaves the specific network fault open.

**Retain** Explain for published ports and Apply and Explain for the publication rule.
Both rule actions have matching guided practice and a proposed check.
**Review** Recognize for loopback.
The check samples it, the supplied request earns no match and explaining the failures already requires application.
Ask students to label the originating host before running each command to see which decision they make themselves.

## Worked example — Week 7, predicting a tally and selecting a row

In [the database work](../../plans/plan/PLAN-07/evidence.md#operations-and-tools), `predict-switch-counts` asks for the tally after Ana switches from A to B in poll 17.
Ben stays at A, giving 1/1.
This applies the latest accepted update rule without requiring SQL.
In `select-key` students identify the poll and voter, then in `adapt-lookup` they keep poll 17 and change Ben's voter ID to Ana's.
Using the composite key is a requirement.
The TA guidance reserves the template naming both columns for use after the unaided attempt.
Even an individual attempt leaves independent choice of columns unresolved.

The guided lecture operation `mark-affected-row` asks for the row and a reason when neither column alone suffices.
The [filter-demo](../../plans/plan/PLAN-07/evidence.md#assessment-coverage) asks how the changed row accounts for the refreshed counts and permits a supplied lookup.
It can sample an explanation of replacement.
It cannot establish independent key selection or a prediction made before seeing the counts.

**Retain** Apply and Explain for the composite key and the latest update, and Apply for distinguishing history from current state.
The key has no directly mapped check.
For the latest update, inspect whether students explain the rule during practice and record predictions before revealing results.
Retain Apply and Explain for a test oracle, the rule used to judge a result.
The switch-back and candidate comparisons exercise application.
The `claim` prompt asks why a total alone can miss a wrong split, but its guidance and earlier explanation practice remain unresolved.
**Leave open** a separate target for preserving the total.
Ask whether students must justify the invariant or only use it while checking individual counts.

## Evidence comparison with `fb1299e`

We compared the eleven resolved plans and nine quiz sets at the course revisions below.
Each revision used its own pinned materials.

| Course | Lectures | Labs | Assessment |
| --- | --- | --- | --- |
| `fb1299e` | `b844a22` | `ccddd50` | `8151d81` |
| `5257780` | `75a3e31` | `6353c89` | `af15d95` |

Match each operation within its scheduled source and compare each relationship by registry ID and action or exact level.
Count a check once regardless of the number of solution steps.
Across 173 operations, all 178 exact level references matched, as did their tool definitions.
The 45 activities with operations still account for 940 minutes.
All 18 checkpoint questions and 45 quiz questions occur once.
Order, guidance, changed cases and sampling conditions matched.
Weekly assumptions and expected outcomes matched after grouping by action.
Grading is unchanged.

Count introduction as exposure in both revisions.
The old format attached annotations to 18 introduced items, but neither evidence collector credited those annotations as student performances.
Knowledge links fell from 117 to 115 and named actions rose from 98 to 99.
The three teaching changes below account for both differences.
One private Week 8 quiz operation also changed from Explain to Recognize because selecting a match supplies no student-authored reason.
The prompt and scoring stayed the same.
The same 12 private review gaps remain without assessment credit for a mapped target.

### Review of the three unclassified links

- **Lab 4, Exercise 2, `explain-destinations`** — Keep guided Explain for loopback.
  After inspecting the binding, students identify whose loopback the SSH shell uses in `locate-loopback`.
  They then explain why the assigned IP fails even from the VM itself.
  Their reason must connect the VM’s loopback interface to the destinations excluded by the binding.
  The supplied commands leave independent destination choice open.
- **Lab 7, Exercise 2, `join-accounts`** — Remove the composite-key prerequisite.
  The [guided comparison](../../plans/plan/PLAN-07/evidence.md#operations-and-tools) joins accounts by voter and compares saved rows.
  The supplied lookup already names both filters.
  Students can report which controls stayed unchanged without choosing a unique row by poll and voter again.
  Keep the application requirement at `select-key` and check who chose the filters before help.
- **Lab 7, Exercise 3, `group-filtered-choices`** — Remove the composite-key prerequisite.
  Students group by poll and choice and repeat with the supplied poll 17 filter.
  The handout prints the query and the TA guidance asks staff to wait for the prediction before offering it.
  The extra A comes from poll 18 and the query never needs a voter ID.
  The earlier `identify-latest` requires applying the latest update rule during diagnosis.
  The separate `explain-counts` step in `filter-demo` samples an explanation of that rule.

Keep the staging repeats and supplied network probes under review.
Ask for a prediction or reason specific to the run before crediting further practice.

## Before wider use

Extend the pilot one detailed week at a time after instructors compare the actual prompts, supplied answers and student work.
Keep changed cases and guidance separate from actions.
No prompt here establishes unaided Recall.
Record why a reviewed procedure supplies no evidence so the next reviewer can distinguish it from a prompt awaiting review.

- **TASK-192** — Use [preparation to review](../../views/preparation.md) to check the timing of the network prompts and the earlier reuse explanation.
  Trace the Week 7 row choice from the guided lecture through the staff pgAdmin demonstration to the supplied psql query.
  Confirm the first unaided decision and any intervening hints before claiming complete preparation.
- **TASK-221** — Compare [indicator progression](../../views/progression.md#indicators) with the actual support.
  The guided mount explanation samples Basic while the proposed minimum for explaining a mechanism is Intermediate.
  Check who chose the probe and the lookup filters before using either demonstration as individual evidence.
