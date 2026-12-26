---
status: reported
---

<!--
This file is generated. Do not edit it directly.
Edit design/pain-points/pp/node_requires_nix.ncl or its imports instead.
Regenerate with render_pain_point_records.py.
-->

# PP:node_requires_nix · Node.js worked only through Nix in the reported setup

## Context and observation

In the previous SET iteration, the Node.js installation failed to work for the lab user, while the Nix version worked.

## Impact

The user had a working alternative.
The error, software versions, operating system, cause and recovery time are unknown.

## Proposed solutions

Provision VM dependencies with system-manager and provide a development shell.
