<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-*/plan.ncl or their imports instead.
Regenerate with render_scope.py.
-->

# Prepare or catch up by week

Choose a week in the [roadmap](../schedule.md).
These goals describe planned work.
They cannot tell you which actions you already performed independently.

Use Moodle for official dates and [check missed work separately](../faq.md#missed-work).

## Week 1

A teammate clones Lecture Polls and tries to run the vote counter for one voter who switches from A to B.
Did the tally start, and did it count the latest vote?

You can [check your setup](../setup.md#before-class) before class or start in Lab 1.

**Your goal** — Use the supplied commands locally, predict both counts and distinguish a missing script from a completed run with stale A by citing both streams and status.

**Planned lab**

1. Check your development environment
2. Run the vote counter
3. Diagnose a failed run

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — The same pinned tools run the counter and predict that only the latest choice counts.
Which observation would show that this holds?
Give a case where it would fail.

[Shell sessions](../../wiki/shell.md#shell-sessions) · [PATH](../../wiki/shell.md#path) · [Nix devShell](../../wiki/devshell.md#compare-command-lookup) · [Python dictionary](../../wiki/python.md#dictionary) · [The latest accepted update determines a replacement value](../../wiki/database.md#latest-accepted-update) · [Standard output and standard error](../../wiki/shell.md#standard-streams) · [Exit status](../../wiki/shell.md#exit-status) · [Week 1 revision](../revision.md#week-1) · [Quiz at the start of session 2](../quizzes.md#what-to-revise)

## Week 2

In poll 17 Ana switches from A to B.
A partner merges a results-link correction and the class still sees the wrong poll results.
Did the tested merge answer both results links?

**Revisit these earlier goals**

- [Week 1](#week-1) — Use the supplied commands locally, predict both counts and distinguish a missing script from a completed run with stale A by citing both streams and status.

**Your goal** — Use the supplied correction and commands to match approval, branch and main checks and both external responses to their revisions before and after deployment.

**Planned lab**

1. Start the baseline
2. Trace the regression
3. Review the correction
4. Check staging

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — Both poll links work on staging for the merged revision, and the change that broke them is identifiable.
Which observation would show that this holds?
Give a case where it would fail.

[Revision identity](../../wiki/integration.md#revision-identity) · [Protected merge](../../wiki/integration.md#protected-merge) · [CI check outcome](../../wiki/integration.md#ci-outcome) · [Week 2 revision](../revision.md#week-2) · [Quiz at the start of session 3](../quizzes.md#what-to-revise)

## Week 3

A student saves a vote.
The team restarts the database container, then replaces it with the same configuration.
The vote is still there after the restart.
After replacement, a lookup for the same poll and voter returns no choice.

**Revisit these earlier goals**

- [Week 1](#week-1) — Use the supplied commands locally, predict both counts and distinguish a missing script from a completed run with stale A by citing both streams and status.
- [Week 2](#week-2) — Use the supplied correction and commands to match approval, branch and main checks and both external responses to their revisions before and after deployment.

**Your goal** — Predict and verify which votes persist under a changed mount configuration.

**Planned lab**

1. Start the recovery environment
2. Recover a stalled save
3. Compare restart and replacement
4. Verify the storage repair

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — Predict what a replacement container will read if it mounts a different volume at the same path.
How would you distinguish a missing vote from a failed read?
Try the [missing vote case](../practice.md#where-did-the-vote-go) and the [greenhouse investigation](../../wiki/examples/data-loss-after-redeployment.md).

[A replacement can reuse mounted data](../../wiki/containers/storage.md#replacement-reuses-mounted-data) · [Week 3 revision](../revision.md#week-3) · [Quiz at the start of session 4](../quizzes.md#what-to-revise)

## Week 4

A developer tests the staging API on the VM.
A teammate tries it from a laptop on the lab network.
The API answers on VM loopback.
The laptop cannot connect at the assigned VM address and port.

**Revisit these earlier goals**

- [Week 2](#week-2) — Use the supplied correction and commands to match approval, branch and main checks and both external responses to their revisions before and after deployment.
- [Week 3](#week-3) — Predict and verify which votes persist under a changed mount configuration.

**Your goal** — Match the staging checkout to the intended revision and explain which path each probe tests.

**Planned lab**

1. Verify the running build
2. Trace the unreachable request
3. Retest the route

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — Both hosts should reach the API while the administrative viewer stays private.
Which observation would show that this holds?
Give a case where it would fail.

[A loopback-only publication excludes direct requests to the host IP](../../wiki/networking.md#loopback-only-publication) · [Week 4 revision](../revision.md#week-4) · [Quiz at the start of session 5](../quizzes.md#what-to-revise)

## Week 5

Mira owns poll 17.
Ana and Ben vote A, Ana switches to B, and Mira tries to close the poll so the class can see the result.
Mira is refused when closing her own poll, although she signed in as a teacher.

**Revisit these earlier goals**

- [Week 4](#week-4) — Match the staging checkout to the intended revision and explain which path each probe tests.

**Your goal** — Distinguish missing authentication from denied access on a changed request.

**Planned lab**

1. Start the local teacher session
2. Trace a teacher session
3. Inspect the ownership check
4. Check both teachers

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — The owner can close poll 17, another teacher cannot, and a signed-out request is refused for a different reason.
Which observation would show that this holds?
Give a case where it would fail.

[Authorization](../../wiki/access.md#authorization) · [Week 5 revision](../revision.md#week-5) · [Quiz at the start of session 6](../quizzes.md#what-to-revise)

## Week 6

Poll 17 is open and the switch of Ana from A to B is a valid vote change.
The API returns the wrong HTTP status for the valid switch, although the stored choice changes.

**Revisit these earlier goals**

- [Week 5](#week-5) — Distinguish missing authentication from denied access on a changed request.

**Your goal** — Pause a second request and explain the result from the caller and the value at the decision.

**Planned lab**

1. Prepare the vote change
2. Trace a vote change
3. Check the status repair
4. Test a switch after closure

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — A valid switch returns success, and a switch after closure is rejected, with the branch value visible at the decision point.
Which observation would show that this holds?
Give a case where it would fail.

[Python debugger](../../wiki/backend.md#python-debugger) · [Week 6 revision](../revision.md#week-6) · [Quiz at the start of session 7](../quizzes.md#what-to-revise)

## Week 7

In poll 41, voter 8 chose A and voter 9 chose B.
Voter 9 switches to A and receives confirmation.
Can the total be right when the choices are wrong?

**Revisit these earlier goals**

- [Week 6](#week-6) — Pause a second request and explain the result from the caller and the value at the decision.
- [Week 3](#week-3) — Predict and verify which votes persist under a changed mount configuration.

**Your goal** — Predict the tally for another poll, adapt the supplied filter and explain what the original check missed.

**Planned lab**

1. Run and verify the application
2. Change a vote
3. Explain two wrong results
4. Compare two repairs

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — Only the latest choice counts, so A should have two votes and B none.
Which observation would show that this holds?
Give a case where it would fail.

[The latest accepted update determines a replacement value](../../wiki/database.md#latest-accepted-update) · [Moving one item between groups preserves the total](../../wiki/database.md#moving-preserves-total) · [Week 7 revision](../revision.md#week-7) · [Quiz at the start of session 8](../quizzes.md#what-to-revise)

## Week 8

Poll 17 ends with Ana switched from A to B and Ben on A, so the expected result is one vote each.
CI is green while a changed vote counts for the wrong choice, because the check compares only the total.

**Revisit these earlier goals**

- [Week 2](#week-2) — Use the supplied correction and commands to match approval, branch and main checks and both external responses to their revisions before and after deployment.
- [Week 7](#week-7) — Predict the tally for another poll, adapt the supplied filter and explain what the original check missed.

**Your goal** — Show which incorrect tally passes and bound the claim supported by the CI run.

**Planned lab**

1. Run the baseline tests
2. Read the passing workflow
3. Test each choice
4. Compare the candidate repairs

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — A check that separates A and B fails on the faulty tally and passes on a correct one, including a zero count.
Which observation would show that this holds?
Give a case where it would fail.

[Test oracle](../../wiki/testing.md#test-oracle) · [Week 8 revision](../revision.md#week-8) · [Quiz at the start of session 9](../quizzes.md#what-to-revise)

## Week 9

On staging, requesting the closed poll 17 result succeeds once and times out on a later attempt.
The dashboard counts failures, but repeated events for one timed-out request make the count hard to read.

**Revisit these earlier goals**

- [Week 4](#week-4) — Match the staging checkout to the intended revision and explain which path each probe tests.
- [Week 6](#week-6) — Pause a second request and explain the result from the caller and the value at the decision.
- [Week 8](#week-8) — Show which incorrect tally passes and bound the claim supported by the CI run.

**Your goal** — Separate duplicate events from failed requests and judge the load report against the requirement.

**Planned lab**

1. Check the staging client
2. Trace two requests
3. Count failed requests
4. Evaluate the results report

No public lab link is listed here.
[Find your release](../README.md#find-my-week).

**Self-check** — Each attempt is matched by request ID to its events, and failed requests are counted distinctly from log events.
Which observation would show that this holds?
Give a case where it would fail.

[Measurement boundary](../../wiki/testing.md#measurement-boundary) · [Week 9 revision](../revision.md#week-9) · [Quiz at the start of session 10](../quizzes.md#what-to-revise)

## Week 10

The result reports two A and zero B instead of one each, although the stored choices show the latest choice of Ana as B.

**Revisit these earlier goals**

- [Week 6](#week-6) — Pause a second request and explain the result from the caller and the value at the decision.
- [Week 7](#week-7) — Predict the tally for another poll, adapt the supplied filter and explain what the original check missed.
- [Week 8](#week-8) — Show which incorrect tally passes and bound the claim supported by the CI run.

**Your goal** — Justify the repair choice and verify the original failure and the working comparison independently.

Check [what you can use](../exam.md#what-you-can-use) and [what to submit](../exam.md#submit-and-freeze-your-work).

**Self-check** — [Compare two shipping repairs](../practice.md#which-shipping-repair-would-you-defend).
Predict both results before revealing them and [defend your choice](../exam.md#defend-a-changed-case).

[Week 10 revision](../revision.md#week-10)

## Week 11

Reproduce decisive evidence from the frozen submission.
Respond to a changed input, requirement or observation under the same independence rules as lab 10.

**Revisit these earlier goals**

- [Week 10](#week-10) — Justify the repair choice and verify the original failure and the working comparison independently.

**Your goal** — Reproduce decisive evidence with tools of your choice.

Check [when to attend](../exam.md#when-to-attend-the-defense).
Keep your submission frozen.

**Self-check** — [Practise a live defense](../exam.md#defend-a-changed-case).
Change the coupon in the [shipping example](../practice.md#which-shipping-repair-would-you-defend).
Predict each fee aloud and explain how you would check it.

[Week 11 revision](../revision.md#week-11)

[Student views](README.md) · [Student handbook](../README.md)
