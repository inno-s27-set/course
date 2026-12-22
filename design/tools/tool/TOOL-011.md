---
key: docker
kind: platform
status: proposed
---

# TOOL-011 · Docker

## Lab setup

Staff provide installation checks and identify the database data directory.

## Example

[OP-015 · Inspect a running container](../../operations/op/OP-015.md)

Run `docker inspect <container>` for the selected database container. Compare the mount destination with the data directory.
