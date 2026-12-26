<!--
This file is generated. Do not edit it directly.
Edit wiki/examples/shipping_fee.ncl or its imports instead.
Regenerate with build.py.
-->

# Two shipping repairs pass the original checks

A fictional shop charges 500 cents for shipping on orders below 5,000 cents.
Shipping is free from 5,000 cents upwards.
The checkout charges 500 cents on a 5,000-cent order.
The existing control checks a 4,000-cent order.

## Predict the disagreement

The old code always charges 500 cents.
One patch waives the fee at exactly 5,000 cents.
The other waives it whenever the subtotal reaches or exceeds 5,000 cents.
Both should fix the reported order and preserve the control.
Which subtotal would separate them?

Move one cent above the threshold while keeping the destination and shipping method fixed.
Write the expected fee and each prediction in cents.

| Subtotal | Required | Equality patch | Threshold patch |
| -------- | -------- | -------------- | --------------- |
| 4,000    | 500      | 500            | 500             |
| 5,000    | 0        | 0              | 0               |
| 5,001    | 0        | 500            | 0               |

## Run each version

Start two copies of build 12 with identical empty carts.
For each row restore the empty cart, add one item at the stated price and inspect the shipping line at checkout.
Both unchanged copies charge 500 cents in all three cases.
Apply one patch to each copy, rebuild and verify the version serving each checkout.

| Subtotal | Equality build E12 | Threshold build T12 |
| -------- | ------------------ | ------------------- |
| 4,000    | 500                | 500                 |
| 5,000    | 0                  | 0                   |
| 5,001    | 500                | 0                   |

## Decide what to keep

The 5,001-cent order disproves the claim that E12 grants free shipping on every qualifying order.
Keep T12 for these carts.
On a fresh checkout T12 again charges 500 at 4,000 and zero at 5,000.
At 4,999 it still charges 500, so the benefit has not spread below the boundary in that case.
Keep the three adjacent amounts as regression checks.
These runs leave discounts and multi-item subtotal calculations untested.

Topics · [Deriving expected behavior](../requirements.md) · [Checking results and measuring time](../testing.md) · [Comparing proposed repairs](../repairs.md) · [Recording and justifying conclusions](../evidence.md)

Terms · [Boundary value analysis](../testing.md#boundary_value_analysis) · [Distinguishing test case](../repairs.md#distinguishing_case) · [Counterexample](../repairs.md#counterexample) · [Regression](../repairs.md#regression)

[All worked examples](README.md)
