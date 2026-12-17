# P001 — Use cookie-based sessions for browser users

The session choice is agreed.
The server-side storage and invalidation details below are proposed for confirmation in the application repository.

## Problem and context

Teachers and students use browsers to make repeated requests to a modular monolith.
The application must identify the caller and enforce access rules on each protected operation.

## Decision and consequences

Use a cookie to carry an opaque session identifier.
Look up the session on the server and check the current user's permissions for the requested resource.
The server can invalidate the session centrally.
It also has to store sessions, expire them and perform lookups.
Verify that a signed-out session cannot be reused and that one teacher cannot access another teacher's restricted exercise.

## Alternative

A signed self-contained token could allow multiple services to validate claims independently.
A previously issued token can retain stale claims until expiration unless the design also checks for revocation or permission changes.
A cookie could transport either representation.

## Revisit when

Reconsider the choice if independently operated services need to validate credentials without contacting the session store.
The [SET staging transport exception](../topics/security.md#why-staging-uses-caddy-as-a-reverse-proxy) is specific to the teaching environment.
Replace this relative link with a versioned course reference when transferring the record.
