<!--
This file is generated. Do not edit it directly.
Edit wiki/evidence.ncl or its imports instead.
Regenerate with build.py.
-->

# Recording and justifying conclusions

## Prediction

A prediction states what you expect to observe if a particular explanation holds.
Record it before the run so an unexpected result remains visible.
The requirement describes what should happen even when your hypothesis predicts a failure.

## Observation

An observation records what a source showed.
An interpretation explains what you think it means.
“Request r8 returned an empty list” is an observation.
“The database lost the records” is an interpretation that still needs a storage check.

Worked examples · [Three explanations for a shortened journey](examples/missing_minutes.md)

<a id="run_record"></a>

## Investigation record

Keep one entry per attempt.
Save the raw evidence before resetting the fixture.
Remove credentials and personal data from shared extracts.

| Field            | What to record                                                               |
| ---------------- | ---------------------------------------------------------------------------- |
| Identity         | Source commit, applied patch, running build, environment and time window     |
| Setup            | Seed, reset check, account role and initial state                            |
| Case             | Ordered actions, exact inputs and requirement                                |
| Before execution | Expected result and prediction for each hypothesis                           |
| After execution  | Actual values, request ID, response, matching event and any independent read |
| Decision         | Which prediction failed, which explanations remain and the next check        |

Link repeated attempts by case name.
Keep their [request IDs](observability.md) distinct.
Label any later database read with its own time and note intervening writes.

<a id="scope_of_evidence"></a>

## Evidence supports a claim only under the observed conditions

State the claim, cite the observations and explain why they favor it over an alternative.
Two changes occurring together establish a correlation.
Use a [controlled comparison](experiments.md) to test whether one caused the other.

For example, a fresh read finds the missing records under the expected account.
That weighs against deletion at read time.
A filter or a later restoration could also explain the observations.
Check the query and intervening writes before claiming a cause.

## Worked examples

- [Three explanations for a shortened journey](examples/missing_minutes.md)
- [Two shipping repairs pass the original checks](examples/shipping_fee.md)

[All concepts](README.md#concepts)
