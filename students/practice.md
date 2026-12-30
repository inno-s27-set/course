# Independent practice

These fictional cases are optional and ungraded.
There’s nothing to submit.
Try each one on paper before opening the explanation.
You can use the [worked examples](../wiki/examples/README.md) afterwards to compare your reasoning.

## Where did the vote go?

Ana voted B in poll 17.
The vote survives a restart, but a replacement container shows no vote for Ana.
The original application stored votes in `/data/votes.db`.
This time the deployment log says **both containers used the same named volume** at `/data` on the same host.

1. Predict what a separate read of the original database would return if the row were gone.
   What if the replacement opened a different file instead?
2. Choose a check that distinguishes those explanations.
   Which identifiers do you need to avoid picking up another vote?
3. Decide what you would inspect next if the row were still there.

<details>
<summary>Inspect the evidence and compare your explanation</summary>

With writes stopped, a read-only connection to `/data/votes.db` finds B for poll 17 and Ana.
The running application reports that it opened `/data/polls.db`.
The same lookup there returns no row.

The original vote is still present.
The [named volume](../wiki/containers/storage.md#named-volume) gives access to both files.
Checking the mount alone would miss the change of filename.
Looking up [both parts of the key](../wiki/database.md#composite-key) rules out finding Ana’s vote in another poll.

In a disposable copy, point the replacement back to the original file and repeat the lookup through the application without voting again.
Seeing B would confirm recovery for this vote.
If the display stays empty, trace the poll and voter used by the application.
Other votes and writes to the newer file still need checking.

</details>

Compare the [greenhouse investigation](../wiki/examples/data-loss-after-redeployment.md), where the volume itself changes.

## Which shipping repair would you defend?

A shop charges 500 cents for shipping unless the order reaches 5,000 cents **after discounts**.
Both repairs give free shipping on a 5,000-cent cart and charge 500 cents on a 4,000-cent cart without discounts.

- Repair A compares the original subtotal with 5,000 cents.
- Repair B subtracts the discount before making the same comparison.

Now a customer applies a 200-cent coupon to a 5,100-cent cart.

1. Predict the required shipping fee and each repair’s fee before looking at the results.
2. Choose what to inspect at checkout and what to keep fixed between runs.
3. Choose another cart that tests whether the shop still gives free shipping exactly at the cutoff after a discount.

<details>
<summary>Inspect the checkout results and defend a choice</summary>

Start each repair with an identical fresh cart, destination and shipping method.
Verify that both checkouts applied the coupon.
The discounted subtotal is 4,900 cents.
The shipping line shows zero on A and 500 cents on B.

This [distinguishing case](../wiki/repairs.md#distinguishing-case) rules out A.
B charges the required fee here, but it could still mishandle equality.
Try a 5,200-cent cart with the same coupon.
The discounted subtotal is exactly 5,000 cents, so shipping must be free.
If B charges a fee there, neither repair meets the rule.
Even a pass leaves combinations of coupons untested.

</details>

Compare the [original shipping example](../wiki/examples/shipping-fee.md) and review [how to defend a changed case](exam.md#defend-a-changed-case).

[Student handbook](README.md) · [Assessment FAQ](faq.md#assessment)
