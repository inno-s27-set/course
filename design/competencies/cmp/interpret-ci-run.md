<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/interpret-ci-run.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:interpret-ci-run · Interpret a CI run

## Description

The student can determine which checks ran for a change, where execution stopped and which results remain unavailable.

## Why it matters

A release reviewer can match the right revision to staging yet mistake a missing API result for a failing assertion.
See the [integration example](../../delivery/verify-release.md#match-a-passing-run-to-the-deployed-revision).

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Match a CI run to a change (`match-run`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use highlighted log headers to explain which run belongs to the supplied revision and event.
  **Evidence.**
  Matching revision and trigger fields.
  **Tools.** None
- **Intermediate.**
  From new logs, select the relevant run and explain why a similar run is irrelevant.
  **Evidence.**
  Run identifier, revision, event and reason for excluding the alternative.
  **Tools.** None
- **Advanced.**
  When reruns share a revision and event, distinguish attempts and explain which results can be combined.
  **Evidence.**
  Attempt history, result provenance and any missing association.
  **Tools.** None

### Locate the step that stopped a job (`locate-stop`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow a marked workflow path and explain the diagnostic at the failed step.
  **Evidence.**
  Job, step and quoted diagnostic.
  **Tools.** None
- **Intermediate.**
  For a changed workflow, follow dependencies and justify which failure blocked a downstream job.
  **Evidence.**
  A dependency path and the failed step’s log message.
  **Tools.** None
- **Advanced.**
  When parallel jobs fail, trace each blocking path and explain where the logs cannot establish a common cause.
  **Evidence.**
  Distinct stopping points, diagnostics and unresolved causal links.
  **Tools.** None

### Determine check outcomes and the next action (`interpret-results`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use supplied status labels to explain why a skipped check has no result and what to do next.
  **Evidence.**
  Passed, failed and skipped checks with a log-supported next step.
  **Tools.** None
- **Intermediate.**
  For another run, classify each check and justify the next action from the available results.
  **Evidence.**
  A status list, unobserved results and the log entry motivating the action.
  **Tools.** None
- **Advanced.**
  When a partial rerun succeeds, reconcile attempts and explain which checks still need execution.
  **Evidence.**
  Per-attempt outcomes, remaining gaps and a justified rerun scope.
  **Tools.** None

### Inspect a GitHub Actions run (`read-actions`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Open the named GitHub Actions job and locate its trigger, ref, checkout and check output.
  **Evidence.**
  Show the run URL and fields with the command and its result or skipped status.
  **Tools.** `TOOL@TOPIC:integration//github-actions`
- **Intermediate.**
  Select the relevant GitHub Actions run among several events for the same head and inspect the executed steps.
  **Evidence.**
  Show the selected run, rejected event and checkout and command evidence.
  **Tools.** `TOOL@TOPIC:integration//github-actions`
- **Advanced.**
  Distinguish reruns and partial retries in GitHub Actions and reconstruct which checks actually ran on the candidate.
  **Evidence.**
  Link attempts to jobs, checkout IDs and step outcomes and identify missing results.
  **Tools.** `TOOL@TOPIC:integration//github-actions`
