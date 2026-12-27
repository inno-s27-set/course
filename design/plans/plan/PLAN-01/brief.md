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

Directory in the pinned lab · `lab-01/lab/exercises/exercise-01`

- ACT@LAB-01//EX-01//checkout · 65 min — Fork the release, verify a clean clone, activate the shell and run the first vote.
- ACT@LAB-01//EX-01//recover · 45 min — Repeat activation in a fresh terminal and record recovery and Docker availability separately.

**Required capabilities**

- CAP@LAB-01//EX-01//restart — A fresh fork exposes the release SHA and a locked shell with LAB_PYTHON pointing to its Python 3.13 executable.

### EX@LAB-01//EX-02

2. Run the vote counter · 25 min

Directory in the pinned lab · `lab-01/lab/exercises/exercise-02`

- ACT@LAB-01//EX-02//trace · 25 min — Predict both writes to Ana’s key and compare the first and switch runs.

**Required capabilities**

- CAP@LAB-01//EX-02//overwrite — Each process rebuilds poll 17 from no votes and prints the surviving choice and both counts.

### EX@LAB-01//EX-03

3. Diagnose a failed run · 45 min

Directory in the pinned lab · `lab-01/lab/exercises/exercise-03`

- ACT@LAB-01//EX-03//capture · 15 min — Capture a working switch and a missing script with separate streams and status.
- ACT@LAB-01//EX-03//compare · 30 min — Review the staged change, compare both cases and reverse the patch.

**Required capabilities**

- CAP@LAB-01//EX-03//classify — Ship the working tally, absent-path control and reversible first-write change together so the same switch can run before, during and after the fault.

## Other requirements

- Expose the dictionary that keeps each voter’s latest choice and a smoke check for a switch from A to B.
  Run it inside the pinned shell from a fresh checkout.
  Ship README.md, flake.nix, flake.lock, tally.py and lab/exercises/exercise-03/change.patch with the generated exercise pages.
  Check Docker separately for later labs.
  Rehearse downloads, shell lookup and recovery on student platforms before release.
- Lecture · predict-latest-choice — Draw the two writes on paper.
- Lecture · dict-prediction — Print the marked loop and before and after rows.
- Lecture · shell-versus-host — Use the Lab 1 shell, absent script and Bash capture commands with a clean checkout.
- Lecture · fresh-checkout — Run the first and switch fixtures with and without the supplied change and reverse it.

## Gaps and verification

- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
