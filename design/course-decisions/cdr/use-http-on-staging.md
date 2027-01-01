<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/use-http-on-staging.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:use-http-on-staging · Use HTTP for disposable staging exercises

SET has [no production environment](../../constraints/con/deployment-access.md).

## Scope and tradeoff

In labs that use [Caddy as a reverse proxy](../../delivery/trace-vote.md#why-staging-uses-caddy-as-a-reverse-proxy), serve the application over HTTP at the student's VM IP address and port on the university network.
This choice concerns application traffic only.
See the separate decisions on [deployment](deploy-from-source.md) and [repository access](use-practice-forks.md#access-and-review).

HTTPS would protect traffic but would require a certificate for the address and an issuer the student laptop trusts.
The university network alone does not protect session cookies from interception.
Use synthetic data and disposable credentials unique to the lab.

## Revisit when

Revisit HTTPS before an exercise uses real accounts, private data or credentials that must survive the lab.
