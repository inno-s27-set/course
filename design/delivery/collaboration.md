# Pair collaboration in individual forks

Use the [student lab routine](../../students/labs.md) for pair work in labs 1–9.
The aim is to help partners explain observations and resolve confusion together.

## Set up a fresh fork for each lab

Walk through [public fork safety and branch protection](../../students/labs.md#set-up-your-fork) before the first push.
Demonstrate once that merging is blocked before approval.

## Repeat in each lab

Use the [author and reviewer steps](../../students/labs.md#take-both-roles) and [approval rules after edits](../../students/labs.md#changes-after-approval).
For example, when the API already returns the wrong count, ask the partner what this rules out and what they would inspect next.
Use the question to start a conversation.

## When a partner is absent or still working

Point students to the [replacement review procedure](../../students/labs.md#when-a-partner-is-absent-or-still-working) before checking [early departure](../assessment/assessment.md#attendance-and-early-departure).

## Outcomes and evidence

| Individual outcome                            | Revised Bloom level | Evidence                                                                                                  |
| --------------------------------------------- | ------------------- | --------------------------------------------------------------------------------------------------------- |
| Explain the role and cost of mandatory review | Understand          | Quiz on what a blocked merge protects and how reviewer absence affects delivery.                          |
| Configure and use a protected fork            | Apply               | Inspect the rule, PR base, author, approval and merged commit in that student's fork.                     |
| Participate as author and reviewer            | Apply               | Observe both partners opening and approving PRs during setup or inspect authorship and approval metadata. |

Peer explanations are formative practice.
PR descriptions and review prose carry no marks.
Approval history establishes participation and provides no measure of the quality of the conversation.

## Instructor preparation

Test with two student accounts on the intended plan.
See GitHub's [protected branch rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [fork permissions](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-permissions-and-visibility-of-forks).
Check the starter repository, example configuration and CI logs for information that should stay private.
The VM checker alone cannot establish who reviewed the change.
Test [automatic peer review verification](../assessment/assessment.md#automatic-peer-review-verification) on the assessment site.
Check that one approval appears as received for the author and given for the reviewer.
Verify that the branch protection settings and assessment site allow a report-only update after approval.
Then change a source file and confirm that the site requires fresh approval even after another report edit.
Confirm that the original reviewer’s approval given still counts, including when the first lookup happens after the source change.
Test the PR link fallback and confirm that a review from another lab does not count.

Proposed fallback for a group of 25 — form 11 pairs and one group of three.
In the trio A reviews B, B reviews C and C reviews A.
Students can arrange a replacement reviewer before the merge deadline.

## Branch practice

Use an issue in the student's fork to describe a supplied symptom.
Practice creating a branch linked to that issue, finding the remote branch locally, switching to it and updating it from its upstream branch.
If the fork has no issue tracker enabled, include enabling it in setup.
Practice renaming a local branch before publishing it, for example when a tentative diagnosis in the name turns out to be wrong.

Check the current branch and upstream before pulling.
Pulling from a named remote branch integrates it into the current branch.
To work on the named branch itself, fetch and switch to it first.
For a quiz, show two workflows with their effects described in words.
Ask which lets the student inspect the remote issue branch without integrating it into the current `main` branch.

Treat conversation prompts as optional.
When partners have different observations, ask them to compare which revision, host and dataset each used.
A TA can model this exchange when helping a pair.

## Conditional Git topics

These are candidate activities to revisit when designing individual labs.
They carry no assessment commitment yet.

| Situation                                                                     | Useful operation                                                 | Scope proposal                                                    |
| ----------------------------------------------------------------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------------- |
| A teammate has updated the shared code while a fix is in progress.            | Update the topic branch and resolve a conflict if edits overlap. | Practice if the lab includes concurrent changes to a shared base. |
| A merged change breaks a working demo.                                        | Revert the commit and retest.                                    | Candidate for a release recovery lab.                             |
| An experiment changes a tracked file and the student wants the original back. | Inspect the diff and restore the selected file.                  | Teach at the first disposable experiment.                         |
| A student must switch tasks with unfinished work.                             | Save and recover work with stash.                                | Troubleshooting reference.                                        |
| A workflow requires replaying private commits on an updated base.             | Rebase a local branch.                                           | Defer unless the workflow requires it.                            |
| A checkout pins another repository to a specific commit.                      | Initialize submodules and inspect the pinned revision.           | Decide after choosing the repository layout.                      |
