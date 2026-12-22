---
key: jq
kind: CLI
status: proposed
---

# TOOL-029 · jq

## Lab setup

If selected, staff supply jq and a sample JSON response with a known field.

## Example

[OP-012 · Send an HTTP request](../../operations/op/OP-012.md)

Save the status response as `status.json` and run `jq '.status' status.json`. Compare the value with the original body.
