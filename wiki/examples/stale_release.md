<!--
This file is generated. Do not edit it directly.
Edit wiki/examples/stale_release.ncl or its imports instead.
Regenerate with build.py.
-->

# A passing test and an old download

A museum’s catalog export should quote titles that contain commas.
The branch is green, but a fresh download still splits `Blue, Winter` into two columns.

## Predict what a successful release would show

If the intended revision `c91` reached staging, the running exporter should report that build.
If the fix works there, a CSV reader should recover the complete title as a single field.
Check those claims separately.

| Evidence                | Observation                                                  |
| ----------------------- | ------------------------------------------------------------ |
| Pull request run        | Formatting passed. Export tests skipped.                     |
| Main branch run         | The report for `c91` includes a passing comma-in-title test. |
| Staging checkout        | Clean, on main at `c91`                                      |
| Exporter on VM loopback | Build `a47`, with a split title                              |

The first run gives no evidence about commas.
The second tests the intended revision.
The working tree has advanced while the process still serves the earlier build.
Without a build identifier, the split title alone could also indicate a regression in the new release.

## Repeat with the verified build

Deploy the artifact built from `c91` to the disposable instance.
Keep the fixture and settings fixed.
The exporter now reports `c91`.
Fetch a fresh file on the VM and again through the public route.
Both files parse with `Blue, Winter` in one field.
This verifies the case on both paths.
If only the external download were stale, compare the proxy’s selected upstream and cache responses.

Topics · [Continuous integration and deployment](../integration.md) · [Checking results and measuring time](../testing.md)

Terms · [Test oracle](../testing.md#test_oracle)

[All worked examples](README.md)
