<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/diagnose-discrepancy.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:diagnose-discrepancy · Diagnose the cause of a discrepancy

## Description

Diagnosis explains how a fault causes an observed symptom and why the evidence favors that explanation.

## Why it matters

During maintenance, the same symptom can originate in different components.
A diagnosis helps the team decide where a change belongs.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Explain why two causes fit the symptom (`compare-causes`)

**Entry** None required · **Minimum** Basic · **Target** Intermediate

- **Basic.**
  Given a lost write and a counting error, explain how either could leave the tally unchanged after a vote changes.
  **Evidence.**
  Two explanations that each connect a different fault to the unchanged tally.
  **Tools.** None
- **Intermediate.**
  For a different failed update, independently choose two plausible causes and explain how each produces the reported result.
  **Evidence.**
  Two causes selected by the student and a sequence of events linking each to the reported result.
  **Tools.** None
- **Advanced.**
  When several faults could interact, separate two causal accounts and identify which assumptions the symptom alone cannot resolve.
  **Evidence.**
  Two causal accounts and the assumptions about interacting faults that the symptom leaves unresolved.
  **Tools.** None

### Choose a distinguishing observation (`choose-observation`)

**Entry** None required · **Minimum** Basic · **Target** Intermediate

- **Basic.**
  Given a stored vote lookup, predict what it will show for a lost write and for a counting error.
  Explain the difference.
  **Evidence.**
  A prediction of the old choice for a lost write and the new choice for a counting error, with a reason for each.
  **Tools.** None
- **Intermediate.**
  For a changed case, independently choose where to inspect the update.
  Justify the predictions and compare them with the observed value.
  **Evidence.**
  The chosen inspection point, two distinct predictions and the observed value that favors one cause.
  **Tools.** None
- **Advanced.**
  When a read may be stale, choose a comparison that checks freshness and explain which causes the results still leave open.
  **Evidence.**
  A comparison that checks freshness, the results and the causes still consistent with them.
  **Tools.** None

### Explain the mechanism (`explain-mechanism`)

**Entry** None required · **Minimum** Intermediate · **Target** Intermediate

- **Basic.**
  Given matched traces of a vote change, follow the marked operation and explain how it produces the wrong tally.
  **Evidence.**
  A trace from the marked operation to the wrong tally that identifies where the count diverges.
  **Tools.** None
- **Intermediate.**
  On a changed input, independently match observations across a boundary and use them to explain both the failure and a working comparison.
  **Evidence.**
  Matched inputs and outputs on both sides of the boundary for each case and a causal explanation of the difference.
  **Tools.** None
- **Advanced.**
  When the fault appears only for some inputs, choose a boundary case, predict the result and test it.
  Explain where the mechanism applies and what remains uncertain.
  **Evidence.**
  A predicted boundary result, the observed result and an explanation of which inputs the mechanism accounts for.
  **Tools.** None

### Identify evidence against the preferred explanation (`challenge-explanation`)

**Entry** None required · **Minimum** Basic · **Target** Intermediate

- **Basic.**
  Given the lost write explanation and a fresh stored vote lookup, explain why finding the new choice would undermine that explanation.
  **Evidence.**
  An explanation of why a fresh read of the new choice contradicts the claim that the write was lost.
  **Tools.** None
- **Intermediate.**
  On a changed case, independently select a check and justify which result would contradict the proposed mechanism.
  **Evidence.**
  A chosen check, a possible result and the precise step in the proposed mechanism it would contradict.
  **Tools.** None
- **Advanced.**
  When a conflicting result could come from a retry, choose how to isolate one attempt and explain what the check can still miss.
  **Evidence.**
  Observations tied to one attempt, the contradiction they would establish and a remaining limitation of the check.
  **Tools.** None
