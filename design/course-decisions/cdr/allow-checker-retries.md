<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/allow-checker-retries.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:allow-checker-retries · Allow retries and keep the best score from one lab attempt

Allow [unlimited automated checks](../../assessment/assessment.md#automated-lab-checks) before the deadline.
For each practice lab, keep the highest total from one completed attempt.

## Why keep a single attempt?

A single try limits checker load but makes an early mistake costly.
Retries let students use feedback to repair and verify the same work.
Combining the best technical result from one attempt with the most complete report from another could give credit for a submission that never existed.
Score [both parts](grade-lab-results.md) together, even if a check fails or a report is missing.

## Revisit when

During a [submission rehearsal](../../assessment/assessment.md#deadline-for-official-checks), compare receipts with recorded scores after a lower-scoring retry and an interrupted run.
If a retry displaces an earned score or queue delays prevent timely feedback, review attempt handling and checker capacity.
