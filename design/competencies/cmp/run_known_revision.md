<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/run_known_revision.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:run_known_revision · Run a known revision

## Expected performance

Given a prepared checkout and a requested revision, the student can establish which code is running and whether it is ready for a repeatable check.

## Why it matters

A teammate needs to know which version produced a result before trying to reproduce it.

## Observable evidence

- Choose the working directory and compare the checkout identifier with the requested revision.
- Start the application from that checkout, reset the fixture and run a relevant smoke test.
- Interpret the exit status and output.
  Report a mismatch even if the test passes.
