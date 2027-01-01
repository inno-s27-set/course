<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/verify-deployed-work.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:verify-deployed-work · Check the running deployment against the submitted configuration

For [staging labs](deploy-from-source.md), compare the course requirements, the [submitted revision](../../assessment/assessment.md#matching-a-deployment-to-a-submission) and the running behavior and configuration.

## Why compare all three?

A working endpoint can depend on a temporary fix that disappears on redeployment.
Matching the running system to the submitted files alone can still accept an incorrect configuration.
Checking all three ties [technical credit](grade-lab-results.md) to the intended behavior and to a change the student submitted.
The checker must identify the running build and allow documented differences between VMs.

## Revisit when

Rehearse the [automated checks](../../assessment/assessment.md#automated-lab-checks) with a stale checkout, a temporary fix and a report-only edit.
If a stale deployment earns credit or a report-only correction forces a rebuild, review which files and settings the checker compares.
