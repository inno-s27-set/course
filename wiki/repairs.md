<!--
This file is generated. Do not edit it directly.
Edit wiki/repairs.ncl or its imports instead.
Regenerate with build.py.
-->

# Comparing proposed repairs

<a id="distinguishing_case"></a>

## Distinguishing test case

A distinguishing test case gives different outcomes under two proposed implementations.
Start with the [requirement](requirements.md) and calculate the expected result.
Read each [diff](patches.md) and write down the condition where the implementations make different decisions.
Choose a reachable input that satisfies that condition.
If the requirement permits both outcomes, the case distinguishes behavior but cannot decide correctness.

Worked examples · [Two shipping repairs pass the original checks](examples/shipping_fee.md)

## Counterexample

A counterexample is one valid case that contradicts a general claim.
A repair that handles only the reported examples can overfit the tests.
Look for constants, special branches or ignored inputs.
Try a different value in the same [input group](testing.md#equivalence_partitioning) and check the exact result.

Worked examples · [Two shipping repairs pass the original checks](examples/shipping_fee.md)

<a id="passing_examples"></a>

## Passing examples leave untested behavior open

Two repairs can agree on every supplied example.
Create a prediction table before running them.
Include the original failure, a previously working control and the distinguishing case.
For each row, record the expected result and both predictions separately from the observations.

## Regression

A regression is behavior that worked before a change and fails afterwards under equivalent conditions.
Establish a [baseline](experiments.md#baseline) for each row in each copy.
Apply one candidate per copy, verify the running build and repeat each row from its starting fixture.

Reject a candidate if a valid case contradicts the requirement.
Recheck the chosen version against the original failure and the control through the user interface.
Preserve a regression test for the defect.
If both repairs fail, report both failures.
If the evidence leaves a tie, say what further check could resolve it.

Worked examples · [Two shipping repairs pass the original checks](examples/shipping_fee.md)

## Worked examples

- [Two shipping repairs pass the original checks](examples/shipping_fee.md)

[All concepts](README.md#concepts)
