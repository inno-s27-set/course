<!--
This file is generated. Do not edit it directly.
Edit wiki/examples/wrong_file.ncl or its imports instead.
Regenerate with build.py.
-->

# A fast download with the wrong file

A fictional photo archive reports that 39 of 40 downloads passed.
On an isolated copy of build 8, two signed-in photographers use separate sessions and synthetic images.
Each may download only their own files.
Each has a file named `cover.jpg`.
Lee’s shows a lake and Sam’s shows a hill.

## Recount the attempts

The target requires at least 95% of scheduled downloads to return HTTP 200 with the requested image within 300 ms inclusive, from dispatch through the last byte.
After warm-up, the clients alternate every 250 ms for ten seconds.
The log confirms all 40 starts, no retries and a final outcome for each.

Lee and Sam each request their own `cover.jpg` twice, with Lee first in both pairs.
The other 36 requests use distinct filenames.

| Client observation          | Attempts |
| --------------------------- | -------: |
| Correct image within 300 ms |       37 |
| Wrong image within 300 ms   |        2 |
| Timeout at one second       |        1 |

The original check counted timely 200 responses.
Comparing the bytes with each owner’s fixture leaves 37 successes.
The target requires 38.
Fast handler times would leave both transfer time and the content error unresolved.
Even a passing percentage would leave a separate privacy violation if anyone received another person’s image.

## Change the order

Both mismatches occurred when Sam requested Sam’s cover after Lee fetched Lee’s.
Confirm the active accounts and stored images.
If the cache reuses the first cover for both accounts, reversing the order should change which image leaks.
Empty the shared cache and repeat those two reads.
Both return the lake.
Clear the cache and reverse the order.
Both return the hill.
The first response predicts the second better than the account does.

Repeat with the cache bypassed.
Each client now receives the expected file.
Inspection shows that the cache groups responses by filename alone.
A direct request by Sam for Lee’s private file is denied at the origin, yet the shared cache can disclose the same bytes through Sam’s own request.

## Verify the change

Disable shared caching for private downloads and clear old entries.
Repeat both orders through the normal route and compare every body.
Check that direct cross-account reads still fail without returning image data.
The short replays now pass.
Run the full workload again before claiming the revised build meets the latency target.

Topics · [Evaluating quality claims](../quality.md) · [Checking results and measuring time](../testing.md) · [Who can change a resource?](../access.md)

Terms · [Measurement boundary](../testing.md#measurement_boundary) · [Test oracle](../testing.md#test_oracle) · [Authorization](../access.md#authorization)

[All worked examples](README.md)
