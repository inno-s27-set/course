<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/run_known_revision.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:run_known_revision · Run a known revision

## Expected performance

Given a prepared checkout and a requested revision, the student can establish which code is running and whether it is ready for a repeatable check.

## Observable evidence

- Choose the working directory and compare the checkout identifier with the requested revision.
- Start the application from that checkout, reset the fixture and run a relevant smoke test.
- Interpret the exit status and output.
  Report a mismatch even if the test passes.

## Practice and individual evidence

- **Lab practice.**
  Run the vote-counting test from a clean checkout, then repeat with two similarly named checkouts.
- **Possible individual demonstration.**
  Show the selected path, revision, command and result.
  Explain whether the run can be used to investigate the report.
- **Passing minimum.**
  None proposed for this target.
  The exam supplies the starting repository.
  A successful replay gives little evidence of choosing between checkouts.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a prepared environment, revision identifier, run and reset instructions and a shell reference.

## Why it matters

A teammate needs to know which version produced a result before trying to reproduce it.
