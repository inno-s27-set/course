<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/interpret_ci_run.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:interpret_ci_run · Interpret a CI run

## Expected performance

The student can determine which checks ran for a change, where execution stopped and which results remain unavailable.

## Why it matters

A release reviewer can match the right revision to staging yet mistake a missing API result for a failing assertion.
See the [integration example](../../plans/integration.md#proposed-practice-and-checks).

## Observable evidence

- Match the run to the revision and triggering event.
- Follow job dependencies to the failed step and cite its diagnostic.
- Distinguish failed, passed and skipped checks and choose the next action supported by the log.
