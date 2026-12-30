<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/reproduce-discrepancy.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:reproduce-discrepancy · Reproduce a discrepancy

## Description

Given a report of unexpected behavior, the student can show when the system departs from a requirement.

## Why it matters

During a customer trial, a teammate needs a repeatable example to investigate a report and a working case to check for regressions.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Justify the expected result (`predict-result`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the supplied clause to explain the expected counts after a vote changes.
  **Evidence.**
  A cited rule and the expected counts derived from it.
  **Tools.** None
- **Intermediate.**
  For a changed report, select the governing requirement and justify the result before replay.
  **Evidence.**
  The relevant clause, case details and a predicted result.
  **Tools.** None
- **Advanced.**
  When the report omits prior state, derive expectations for plausible histories and explain what must be known to claim failure.
  **Evidence.**
  Conditional predictions linked to the requirement and the missing starting fact.
  **Tools.** None

### Reproduce and record the symptom (`replay-symptom`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the reset and input sequence and explain where the observed result differs.
  **Evidence.**
  Starting fixture, ordered inputs, expected and actual results.
  **Tools.** None
- **Intermediate.**
  For another report, select the state and inputs needed to repeat the discrepancy and justify their relevance.
  **Evidence.**
  A repeatable sequence with the initial state and observed mismatch on replay.
  **Tools.** None
- **Advanced.**
  When the symptom is intermittent, vary one suspected condition across resets and explain the limits of repeatability.
  **Evidence.**
  Trial records with starting states, inputs, outcomes and conditions under which reproduction remains unreliable.
  **Tools.** None

### Find a nearby working case (`find-control`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Run a supplied comparison and explain what changed from the failing case.
  **Evidence.**
  Paired outcomes and the changed input or starting condition.
  **Tools.** None
- **Intermediate.**
  For a new failure, construct a nearby passing case and justify what the contrast isolates.
  **Evidence.**
  Two reproducible cases, their expected and observed results and the controlled difference.
  **Tools.** None
- **Advanced.**
  When changing one input also changes state, refine the comparison and explain any remaining confounder.
  **Evidence.**
  Matched replays, the isolated difference and any factor still varying.
  **Tools.** None
