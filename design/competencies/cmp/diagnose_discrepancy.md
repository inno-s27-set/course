<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/diagnose_discrepancy.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:diagnose_discrepancy · Diagnose the cause of a discrepancy

## Expected performance

The student can explain how a fault causes the observed symptom and why the evidence favors that explanation.

## Observable evidence

- Give two explanations that fit the symptom alone, even if the cause is already known.
- Choose an observation that distinguishes them and predict the result under each explanation.
- Match observations for the same input across a boundary and explain how the fault produces the symptom and why the comparison case works.
- State what result would undermine the preferred explanation.

## Proficiency by indicator

Judge each action separately and record any guidance supplied. Leave unobserved actions unclassified. These levels do not set passing requirements.

### Explain why two causes fit the symptom (`compare_causes`)

- **Basic.**
  Given a lost write and a counting error, explain how either could leave the tally unchanged after a vote changes.
- **Intermediate.**
  For a different failed update, choose two plausible causes and explain how each produces the reported result.
- **Advanced.**
  When several faults could interact, separate two causal accounts and identify which assumptions the symptom alone cannot resolve.
- **Evidence.**
  Two accounts that each connect a possible fault to the same symptom.
- **Support.**
  Students may have seen the repair. Credit the reasoning even when the causes were supplied. Original discovery is unnecessary.

### Choose a distinguishing observation (`choose_observation`)

- **Basic.**
  Given a stored vote lookup, predict the old choice for a lost write and the new choice for a counting error. Explain the difference.
- **Intermediate.**
  For a changed case, independently choose where to inspect the update and justify why the two causes predict different results there.
- **Advanced.**
  When a read may be stale, choose a comparison that checks freshness and explain which causes the results still leave open.
- **Evidence.**
  The inspection point, a prediction for each cause and the observed value that favors one.
- **Support.**
  A supplied lookup shows how the student interprets it. To judge independent selection, leave the inspection point open on a changed case.

### Explain the mechanism (`explain_mechanism`)

- **Basic.**
  Given matched traces of a vote change, follow the marked operation and explain how it produces the wrong tally.
- **Intermediate.**
  On a changed input, independently match observations across a boundary and use them to explain both the failure and a working comparison.
- **Advanced.**
  When the fault appears only for some inputs, predict and test a boundary case. Explain where the mechanism applies and what remains uncertain.
- **Evidence.**
  Matched inputs and outputs on both sides of the boundary, with an explanation of why the cases diverge.
- **Support.**
  Students may cite a patch or use supplied traces. Record who matched the observations and who explained the difference.

### Identify evidence against the preferred explanation (`challenge_explanation`)

- **Basic.**
  Given the lost write explanation and a fresh stored vote lookup, explain why finding the new choice would undermine that explanation.
- **Intermediate.**
  On a changed case, independently select a check and justify which result would contradict the proposed mechanism.
- **Advanced.**
  When a conflicting result could come from a retry, isolate one attempt and explain what the check can still miss.
- **Evidence.**
  A specific result and the step in the causal account it would contradict.
- **Support.**
  A supplied counterexample lets students explain the contradiction. Leave the check and its predicted result open to observe independent selection.

## Evidence in the exam pilot

- **Lab practice.**
  Contrast a lost write with a counting error.
  Predict the stored choice in each case.
- **Individual submission.**
  Report two causes, their distinct predictions and the observation that favors one.
  Explain the faulty operation and why the comparison works.
- **[Proposed minimum](../../assessment/grading.md#proposed-minimums) · Investigation.**
  The mechanism must account for both cases.
  Students may cite the patch that revealed the cause.
  Assess how the evidence distinguishes the explanations without requiring original hypotheses or a particular order of discovery.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

[Reproduction](reproduce_discrepancy.md) and [tracing](trace_behavior.md).

## Permitted support

See the [shared conditions for independent work](../README.md#conditions-for-independent-work).

## Why it matters

During maintenance, the same symptom can originate in different components.
A diagnosis helps the team decide where a change belongs.
