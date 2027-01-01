{
  key = "allow-checker-retries",
  title = "Allow retries and keep the best score from one lab attempt",
  status = "Current practice lab policy",
  introduction = m%"
    Allow [unlimited automated checks](../../assessment/assessment.md#automated-lab-checks) before the deadline.
    For each practice lab, keep the highest total from one completed attempt.
  "%,
  sections = [
    {
      heading = "Why keep a single attempt?",
      text = m%"
        A single try limits checker load but makes an early mistake costly.
        Retries let students use feedback to repair and verify the same work.
        Combining the best technical result from one attempt with the most complete report from another could give credit for a submission that never existed.
        Score [both parts](grade-lab-results.md) together, even if a check fails or a report is missing.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        During a [submission rehearsal](../../assessment/assessment.md#deadline-for-official-checks), compare receipts with recorded scores after a lower-scoring retry and an interrupted run.
        If a retry displaces an earned score or queue delays prevent timely feedback, review attempt handling and checker capacity.
      "%,
    },
  ],
} | (import "../decision.ncl")
