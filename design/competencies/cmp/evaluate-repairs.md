<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/evaluate-repairs.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:evaluate-repairs · Evaluate competing repairs

## Description

The student can compare supplied changes against mandatory requirements and explain tradeoffs using the priorities staff provide.

## Why it matters

A reviewer must be able to spot a change that passes existing tests while violating a requirement on an uncovered case.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Predict each patch’s behavior (`predict-patches`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given highlighted edits, explain what each patch will return for the reported case.
  **Evidence.**
  One predicted result per patch tied to the changed operation.
  **Tools.** None
- **Intermediate.**
  When patches fix the same example, choose a changed input and justify separate predictions.
  **Evidence.**
  Input and predicted outputs traced to each patch’s logic.
  **Tools.** None
- **Advanced.**
  When two patches agree on ordinary cases, vary a boundary assumption and explain where predictions remain conditional.
  **Evidence.**
  Boundary predictions for each patch and the assumptions behind them.
  **Tools.** None

### Test competing patches under comparable conditions (`compare-runs`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Reset before testing each patch on the supplied case and explain why each needs its own run.
  **Evidence.**
  Separate results with the same recorded initial state and input.
  **Tools.** None
- **Intermediate.**
  Choose a case exposing a plausible mistake, test each candidate separately from the same state and justify the comparison.
  **Evidence.**
  A distinguishing case, mistake it targets, reset evidence and per-patch observations.
  **Tools.** None
- **Advanced.**
  When earlier runs influence later ones, adapt the comparison to isolate shared state and explain any remaining bias.
  **Evidence.**
  Baseline checks, repeated comparisons and a limit on attributing differences to patches.
  **Tools.** None

### Justify each patch’s result against mandatory criteria (`judge-criteria`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the supplied criteria table to judge each patch and explain which observations justify the verdicts even for an exact reversal.
  **Evidence.**
  An observation and verdict for each required row, including the reversal.
  **Tools.** None
- **Intermediate.**
  For a [changed comparison](../README.md#when-both-repairs-pass-the-example), select evidence for each mandatory criterion and defend each verdict.
  **Evidence.**
  Patch-by-criterion results tied to requirements, with unsupported cells marked unknown.
  **Tools.** None
- **Advanced.**
  When measurements straddle a threshold, apply the supplied decision rule and explain which verdicts remain uncertain.
  **Evidence.**
  Measurements, applicable rule and justified verdicts or unresolved cells for each candidate.
  **Tools.** None

### Determine which patches qualify (`screen-candidates`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given a failed mandatory check, explain why the affected patch cannot qualify.
  **Evidence.**
  The excluded candidate and decisive failure.
  **Tools.** None
- **Intermediate.**
  For a new set of verdicts, justify exclusions, reject all if each fails and flag missing evidence that blocks selection.
  **Evidence.**
  A decision for every patch and the failed or unanswered criterion behind each exclusion or deferral.
  **Tools.** None
- **Advanced.**
  When evidence is incomplete across several patches, distinguish decisive failures from open cases and explain what could change the shortlist.
  **Evidence.**
  Definite exclusions, eligible patches and observations still needed for undecided candidates.
  **Tools.** None

### Weigh tradeoffs among qualifying patches (`weigh-tradeoffs`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given two eligible patches and a stated priority, explain the cost of the preferred option.
  **Evidence.**
  The gain and sacrifice linked to the priority.
  **Tools.** None
- **Intermediate.**
  For changed measurements, choose among qualifying repairs and justify the choice using staff priorities.
  **Evidence.**
  A comparison of benefits and costs with a reason for the preference.
  **Tools.** None
- **Advanced.**
  When the preferred repair depends on workload, compare regimes and explain where supplied priorities leave a tie.
  **Evidence.**
  Conditional preferences, supporting measurements and a limit on ranking.
  **Tools.** None

### Apply and verify the selected repair (`verify-selection`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the supplied application steps and explain both replay results.
  **Evidence.**
  Applied patch identity and expected and actual results for the failure and working case.
  **Tools.** None
- **Intermediate.**
  Apply the selected patch, replay the failure and working case, and explain whether the results support keeping the patch.
  **Evidence.**
  The resulting change and independent verdicts on the original failure and working comparison.
  **Tools.** None
- **Advanced.**
  When the working case changes after application, isolate setup effects and explain whether the selection still holds.
  **Evidence.**
  Clean replays of both cases, any regression and the remaining uncertainty about the selected patch.
  **Tools.** None
