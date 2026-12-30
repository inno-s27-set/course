# Course reference and early troubleshooting

Introduce users and permissions in the lecture for the first lab that needs them.
Make troubleshooting available before the first setup task.
Looking up a topic early carries no expectation of mastering it before instruction.

Follow the [rules for independent work](independent-work.md) when choosing references, tools and help for each setting.

## Counting current votes

Use the [current votes view](../delivery/trace-vote.md#find-the-changed-row-and-explain-both-counts) with one row per poll and voter.
Filter by poll before grouping by choice.
Count an absent choice as zero.
If the source stores every change, select the latest accepted choice for each voter in that poll first.

> **Example — Lecture Polls.**
> Ana and Ben choose A.
> Ana switches to B.
> A falls from two to one and B rises from zero to one.
> The total stays at two.

## Commands in lab guides

For guided practice, put the runnable command beside the step that uses it.
Specify the host, working directory, any values to substitute and the observation that matters.
Link to the wiki for an explanation of the operation and its options.
Keep routine setup commands available even in later labs.

For independent practice, give the symptom, constraints and success criteria.
Leave the choice of operation and target to the student.
Allow wiki lookup throughout and ask what the result means for the next step.

### Reducing guidance within and across labs

Guide the first use of each new operation, even late in the course.
Within the same lab, change the input or symptom and let students choose the next step.
If an intermediate prompt is useful, name the observation to collect and leave the method open.
Across labs, give fewer diagnostic hints and expect students to choose previously practiced operations independently.
Keep routine setup instructions and wiki access available throughout.

For each investigation, identify the new operation, the earlier practice students can draw on and the decision they must make unaided.
See the [week 9 example](../delivery/evaluate-evidence.md#guidance-in-week-9).

### Example from container recovery

**Guided step** — On your laptop, open a terminal in the lab checkout containing the Compose file.
Run `docker compose ps` and match the application and database service names to the diagram.
Which services are running?
What evidence would you still need to know whether the application handles requests?

**Independent variant** — A request times out after a deployment.
The database must stay available.
Show which service needs attention, recover it and verify the request and the existing record.

## Help at the point of failure

Follow the pattern in Toolkit lab 8, especially the [setup port conflict](../../external/inno-se-toolkit/se-toolkit-lab-8/lab/setup/setup-simple.md#L229) and [task 2 service checks](../../external/inno-se-toolkit/se-toolkit-lab-8/lab/tasks/required/task-2.md#L119).
See also the earlier [task writing conventions](../../external/inno-se-toolkit/se-toolkit-lab-8/contributing/conventions/writing/tasks.md#419-recovery-guidance).
The examples require the local external checkout.

- **Unexpected blocker.**
  Immediately after the expected result, add a short troubleshooting section for the two or three most likely failures.
  Lead with the visible symptom, give a safe check and recovery step, then repeat the checkpoint.
  Link to the wiki for reusable procedures.
- **Intended investigation.**
  State the expected broken behavior so students know they have reached the exercise.
  Offer optional, collapsible hints that progressively identify the relevant layer, observation and command.
  Students can consult the wiki, discuss with a partner or ask the TA at any point without losing lab credit.
- **Complete repair.**
  Make the ordered commands, patch applications and verification steps available during the lab.
  For independent practice, put the sequence in a separate expandable section so students can try first.
  Include intermediate results for chained faults and a way to replay the original failure.

### Check your understanding

End each exercise with one [checkpoint](../assessment/assessment.md#exercise-checkpoints).
Publish one or more [questions](../assessment/assessment.md#placement-in-lab-tasks) there under “Check your understanding”.
A TA may ask any of them.
Keep simpler prompts that only guide the work in the activity instructions.
Use the same checkpoint heading in the instructor guide for expected responses and TA hints.
Keep investigation hints available to students separately.

### Example from week 7

**Checkpoint** — With the faulty fixture, closed poll 17 shows A=3 and B=0.
That incorrect count is the starting condition.

**Check your understanding**

- Show which poll you opened and where you see both counts.
- How would you reproduce this observation for a teammate?

A TA may ask you to demonstrate one of these.
No written answers are required.

**Troubleshooting**

- **The page is unreachable.**
  Check the lab service status and address, restart any stopped required service and reload poll 17.
- **The tally is already 1/1.**
  Check the running revision and fixture against the starting instructions.
  Use the supplied replay procedure if the repair is already active.

<details>
<summary>Hint 1 — Where could the extra records enter?</summary>

Compare the requested poll with the poll IDs returned by the repository.

</details>

<details>
<summary>Hint 2 — What should the first repair change?</summary>

Only Ana and Ben voted in poll 17.
Which of the three rows belongs to poll 18?

</details>

In the released lab, follow these hints with the tested query and the full repair sequence.
The [counting investigation](../curriculum/week-7.md#week-7-example-to-pilot) specifies the intermediate checks.
After filtering, 2/0 is the right total but the wrong tally.
Verify the returned rows before investigating the calculation.

## Proposed reference structure

Use two routes into the same material.
Link lab steps directly to relevant sections and give students a searchable symptom index for unexpected failures.
A concept page should explain the idea, connect it to adjacent concepts, give an observable example and link back to relevant symptoms.

The previous [devShell page](../../external/inno-se-toolkit/se-toolkit-lab-8/wiki/nix-devshell.md) links tools, environment variables, shell sessions and development environments.
The [SSH page](../../external/inno-se-toolkit/se-toolkit-lab-4/wiki/ssh.md#permission-denied-publickey) indexes errors by their actual messages.
Reuse these patterns.
Check any copied commands against this year's supported environments.

## Instructor wiki checkout

Each course checkout includes the [student reference](../../wiki/README.md) in `wiki/`.
Switching course revisions also switches the reference.
Keep lab-specific paths, startup commands and expected results in the lab.

### Propose a wiki change

Edit `wiki/` on a course branch and include the changes in a course pull request.
Follow the [wiki contribution guide](../../wiki/CONTRIBUTING.md) to test examples and preserve released links.
Keep instructor notes and solutions outside the wiki.

## Navigation test

Students should be able to open the relevant explanation from a lab step and resume at that step without losing their place.
Setup help must be available while the development environment is still broken.

Give the same novice two tasks in a fresh checkout before starting any services.

1. Follow a link from a lab step to the exact devShell section, open a related concept and return to the original instruction.
2. Find help for `Permission denied (publickey)` starting only with the error message.

Observe lost positions, time searching and requests for help.
If navigation or search causes difficulty, compare a locally served site rendering both lab and wiki with the same tasks.
Retain a direct Markdown route to setup help.

## Example day-one index

| Symptom                                     | First observation                                                                                                 | Follow-up                                                                                                        |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `pnpm: command not found`                   | Check the host and working directory, then run `command -v pnpm` before and after entering the supplied devShell. | If it appears only inside the shell, explain how the shell finds executables through PATH.                       |
| SSH reports `Permission denied (publickey)` | Check the target host, remote username and selected identity against the VM instructions.                         | Follow the SSH authentication guide. File permissions on the destination directory are checked only after login. |
| A local command cannot write a file         | Run `whoami`, `pwd` and `ls -ld .` in the affected directory. Inspect the file itself if it exists.               | Compare the acting identity with ownership and permissions. A service may run as a different user.               |

If unresolved, give the TA the command, host, directory, relevant error and checks already attempted.
Keep secrets and private keys out of screenshots and shared output.

## Later lesson on users and permissions

When the first relevant failure occurs, explain user and group identity, file ownership, permissions, process identity and the effect of elevated privileges.
Use a failed write to a supplied lab directory.
Ask students to identify the process user, compare it with the directory permissions and predict which change would allow the intended write.
Verify the repair under the original identity.
For an individual quiz, give a case where the student can write but a service cannot and ask which identity and directory evidence would explain the difference.

## Rehearse the exercises

Check the [starting states and resets](rehearsal.md#investigation-structure), [practice budget](rehearsal.md#practice-budget) and [deployment timing](rehearsal.md#deployment-and-reporting) before a trial.
