<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/interpret_ci_run.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:interpret_ci_run · Interpret a CI run

## Expected performance

The student can determine which checks ran for a change, where execution stopped and which results remain unavailable.

## Observable evidence

- Match the run to the revision and triggering event.
- Follow job dependencies to the failed step and cite its diagnostic.
- Distinguish failed, passed and skipped checks and choose the next action supported by the log.

## Practice and individual evidence

- **Lab practice.**
  Read a build failure that prevents the vote-counting tests from starting.
- **Possible individual demonstration.**
  Inspect a run where unit tests passed but API setup failed.
  Show which assertion results are missing and what to inspect before rerunning.
- **Passing minimum.**
  None proposed for this target.
  Students can verify a candidate locally without reading a workflow.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

Use the revision identified when [running a known revision](run_known_revision.md).

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a workflow diagram, revision and two short run logs.

## Why it matters

A release reviewer can match the right revision to staging yet mistake a missing API result for a failing assertion.
See the [integration example](../../plans/integration.md#proposed-practice-and-checks).
