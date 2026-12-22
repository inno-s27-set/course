---
key: loopback_only_publication
status: proposed
---

# PRIN-003 · A loopback-only publication excludes direct requests to the host IP

When the only [published port](../../concepts/concept/CONCEPT-005.md) binds to [loopback](../../concepts/concept/CONCEPT-004.md), a direct request to the host’s non-loopback address cannot use that mapping.
This holds even when the client runs on the host itself.

[Send the same request](../../operations/op/OP-012.md) to both addresses in the [staging example](../../topics/networking.md#worked-example).
If the host receives the expected response on its assigned address, look for another mapping or route.
An SSH tunnel changes the test because the remote end can connect over loopback.
