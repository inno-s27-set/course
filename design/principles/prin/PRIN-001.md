---
key: restart_preserves_writable_layer
status: proposed
---

# PRIN-001 · A container keeps its writable layer across restarts

Stopping and starting the same container preserves its [writable layer](../../../wiki/containers/storage.md#container_writable_layer).
Removing the container discards that layer.

A file saved only in that layer remains after a restart, assuming the application leaves it alone.
A new container from the same image has its own layer and cannot recover that file from the image.

In the [storage investigation](../../topics/containers.md#worked-example), inspect the container before and after each step.
Compare container IDs to check whether the test actually replaced the container.
