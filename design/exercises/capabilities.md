# Capabilities

## CAP-001

**Save and retrieve an identifiable record.** Write a distinctive value and retrieve it by a stable key.
Repeat the lookup after an intervention and distinguish absence from a failed request.

## CAP-002

**Restart one service.** Stop and start the target service while retaining its container identity and leaving other services running.

## CAP-003

**Replace one service container.** Recreate the target from the same configuration with a new container ID and a fresh writable layer.
Leave other services and named volumes intact.

## CAP-004

**Trace a write to storage.** Read the running container ID, the effective data directory and mount sources and destinations.
Determine which mount, if any, covers the write.

## CAP-005

**Reattach persistent storage.** Change the mount destination, write through it and reuse the same named volume after replacement.
Verify the value again and distinguish that volume from a fresh empty one at the same path.
