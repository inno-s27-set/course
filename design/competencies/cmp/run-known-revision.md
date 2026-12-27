<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/run-known-revision.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:run-known-revision · Run a known revision

## Description

Given a prepared checkout and a requested revision, the student can establish which code is running and whether it is ready for a repeatable check.

## Why it matters

A teammate needs to know which version produced a result before trying to reproduce it.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Match a checkout to the requested revision (`identify-checkout`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the marked directory and explain how its revision compares with the request.
  **Evidence.**
  Working path, requested identifier and actual identifier.
- **Intermediate.**
  Among prepared directories, select a checkout and justify the choice from its revision.
  **Evidence.**
  Selected path and identifier comparison with a reason for excluding a different checkout.
- **Advanced.**
  When directories share a revision but contain local edits, check the differences and explain what the identifier alone establishes.
  **Evidence.**
  Revision matches, working tree differences and a qualified identity claim.

### Start a repeatable smoke check (`start-and-check`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the supplied start and reset instructions, run the example smoke test and explain what it exercises.
  **Evidence.**
  Launch directory, reset result, test command and observed output.
- **Intermediate.**
  For a changed scenario, start from the selected checkout, reset the fixture, then choose, run and justify a smoke test.
  **Evidence.**
  Launch and reset records, the test result and a reason the test exercises the required behavior.
- **Advanced.**
  When an older process may still serve requests, isolate the intended instance and explain what the smoke check can verify.
  **Evidence.**
  Process-to-checkout evidence, a fresh fixture and a scoped smoke result.

### Distinguish a startup failure from an incorrect result (`interpret-run`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use supplied commands to distinguish a missing script from a completed run with incorrect output.
  **Evidence.**
  Standard output, standard error and exit status for both runs, with the expected result and a reason for each verdict.
- **Intermediate.**
  For a different failed run, select a control that distinguishes command lookup, program startup and result errors.
  **Evidence.**
  A justified control, matched observations and the earliest failure they establish.
- **Advanced.**
  When a wrapper hides a failed step, isolate that step and explain which success claims still hold.
  **Evidence.**
  Separate results and statuses for the wrapper and the underlying step with a bounded conclusion.

### Judge readiness from revision and test evidence (`judge-readiness`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use supplied output and exit status to explain why a passing test can accompany a revision mismatch.
  **Evidence.**
  Both test signals and an explicit mismatch report.
- **Intermediate.**
  For a new run, reconcile revision, exit status and output and justify proceeding or stopping.
  **Evidence.**
  A readiness decision citing each signal and any conflicting evidence.
- **Advanced.**
  When a command exits successfully despite skipped work, inspect the output and explain which readiness claims remain open.
  **Evidence.**
  Evidence of skipped work, identity comparison and a qualified decision.
