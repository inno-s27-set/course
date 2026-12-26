<!--
This file is generated. Do not edit it directly.
Edit wiki/investigation.ncl or its imports instead.
Regenerate with build.py.
-->

# Investigating a failure

## Failure

A failure occurs when observed behavior violates a requirement.
A symptom is the clue that starts the investigation.
First check the [expected behavior](requirements.md), reproduce the action with fixed inputs and record the first discrepancy.

A receipt shows a delivery fee twice.
A duplicated addition in the program is a possible **fault**.
The inflated subtotal in memory is an **error**.
Charging the customer too much is a **failure**.
The receipt alone leaves open whether the customer was overcharged.

## Hypothesis

A hypothesis is a proposed explanation you can test.
Write competing explanations and predict an observation that would contradict each one.
Ruling out an explanation this way is called falsification.

If only the receipt template repeats the fee, the payment record should contain the correct charge.
If the system charged the inflated total, that record should show the larger amount.
Check the currency, transaction ID and settlement status before comparing amounts.

Worked examples · [Three explanations for a shortened journey](examples/missing_minutes.md)

<a id="shared_prediction"></a>

## A shared prediction cannot distinguish two explanations

Both explanations predict the same printed receipt.
Printing another copy can establish repeatability while leaving the cause open.
Choose a boundary where the predictions differ.
If neither prediction holds, revisit the assumptions instead of choosing the closer answer.

Worked examples · [Three explanations for a shortened journey](examples/missing_minutes.md)

<a id="fault_localization"></a>

## Fault localization

Fault localization narrows the search for the defect by checking intermediate results.
Follow one [request](observability.md) through the [components](architecture.md).
Compare the values a component received and produced with its contract.
Correct inputs and a wrong output narrow the search to that operation and its dependencies.

Inspect the [executed branch](backend.md) in a controlled replay.
Give the replay its own ID.
Test the suspected cause by [changing one condition](experiments.md) and predicting the effect.
A root cause explains how the failure arose.
Name the mechanism and the evidence for it, including any causes still possible.

## Worked examples

- [Three explanations for a shortened journey](examples/missing_minutes.md)

[All concepts](README.md#concepts)
