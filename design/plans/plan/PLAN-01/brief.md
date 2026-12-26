<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-01/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 1 · A teammate cannot start the application

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-01//EX-01

1. Check your development environment · 110 min

Draft exercise.
No implementation available.

Verify that you can access the lab repository, enter the Nix environment and reach the Docker daemon.
Resolve any blocker and repeat the check.

Record which checks passed.
If one failed, include the result after the fix.
Note any step you could complete only on a partner’s machine.

**Required capabilities**

Not specified yet.

### EX@LAB-01//EX-02

2. Run the vote counter · 25 min

Draft exercise.
No implementation available.

Fork the repository and enter the development shell in a fresh checkout.
Locate Python inside the shell.
Predict the tally when one voter switches from A to B, then run the supplied counter.

Compare your prediction with the output and identify the dictionary entry that changed.

**Required capabilities**

Not specified yet.

### EX@LAB-01//EX-03

3. Review a patch and repeat the check · 45 min

Draft exercise.
No implementation available.

Use a clean fork with the supplied counter, smoke test and review patch.
Enter the development shell and run the test.

Apply the guided patch and review its diff in a pull request.
Open a fresh terminal, enter the shell again and repeat the smoke check.

Show the reviewed change and the result from the new terminal.
Which setup steps did you need to repeat?

**Required capabilities**

Not specified yet.

## Other requirements

- Expose the dictionary that keeps each voter’s latest choice and a smoke check for a switch from A to B.
  Run it inside the pinned shell from a fresh checkout.
  Leave the browser and database out of the setup exercise.

## Gaps and verification

- Define activities for the scheduled exercises.
- Specify the lecture activities and their software needs.
- Identify the checks and their evidence.
- EX@LAB-01//EX-01 lacks a lab implementation.
- EX@LAB-01//EX-02 lacks a lab implementation.
- EX@LAB-01//EX-03 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
