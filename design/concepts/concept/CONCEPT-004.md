---
key: loopback_address
status: proposed
---

# CONCEPT-004 · Loopback address

<!-- Generated from CONCEPT-004.ncl by render_concept_records.py -->

A loopback address such as `127.0.0.1` points back into the network environment where the client runs.
The same address in a laptop browser and in a shell on a VM reaches two different places.

[Student reference](../../../wiki/networking.md#loopback_address)

> **Example.**
> In the [staging example](../../topics/networking.md#worked-example), opening an SSH shell moves the command to the VM.
> The laptop browser still uses the laptop’s loopback unless a local listener forwards its request.
