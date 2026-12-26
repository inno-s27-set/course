# Proposed security scope

Student reading and examples in [Who can change a resource?](../../wiki/access.md).
Worked investigation in [A fast download with the wrong file](../../wiki/examples/wrong_file.md).

## Worked example

In [the ownership check](#proposal--verify-who-can-close-a-poll), Jo owns open poll 17.
Kim also teaches but does not own it.
Use only the supplied practice instance and disposable accounts.
In separate browser profiles, confirm the active identities of Jo, Kim and Ana.
Before either teacher acts, check that poll 17 is open, that Jo owns it and that Ana’s saved choice for this poll is A.
Predict the outcome before each action.
Record the method, target, status and relevant response fields without credentials.
Interpret responses using the supplied contract.

1. Kim asks to close poll 17.
   Expect a permission denial.
   Refresh the authoritative poll state in Jo’s session and verify it is still open.
2. Have Ana change A to B.
   Confirm acceptance and read back B for Ana and poll 17.
   A denial message alone could hide a state change.
3. With the poll still open, Jo sends the same close action.
   Expect success and a fresh closed state.
   Ana’s attempt to switch back must now fail.
   Verify B remains her latest choice.

What if Kim’s session expired?
A missing-session response leaves the ownership rule untested.
Restore Kim’s session and recheck the starting state before repeating.
If the poll closed despite the missing session, record that failure before resetting the fixture.
A hidden close button alone tells us nothing about enforcement by the server.

[Week 5](plan/PLAN-05/README.md) distinguishes a missing session from denial of permission to close a poll.

Integrate two cases into deployment, architecture and observability.
The university offers an optional security specialization later in the degree.
SET has no security track and cannot assume that students will take the specialization.
The following cases focus on decisions students will face when operating the supplied system.

## Two operating scenarios

- In SET, each student operates an individual instance.
  Use separate seeded identities to compare the owner and another teacher.
- For a shared lecture, many voters may switch just before closing.
  Enrollment alone gives no peak concurrency or acceptable wait time.
  A successful individual lab deployment provides no evidence of capacity at that scale.

## Deployment and secrets

The project uses a `.env` file for simplicity.
It is easy to configure on a single VM.
Anyone able to read that file can obtain the values it contains.
A Git ignore rule does not restrict access on the VM.

Use dummy values to distinguish the committed example from the local file.
Ask students which copies of a credential might be exposed by a shared screenshot, a Git commit or access to the staging account.
Students should explain the exposure and recognize when a credential must be replaced.

## Individual quiz

Ana’s account sends a change at 10:00.
The service stops responding at 10:01.
The logs contain no completion event for that request.
Which claims does the evidence support?

The records establish the account and sequence of events.
The cause of the outage, the person at the keyboard and the fate of the write remain uncertain.
Check the stored choice, concurrent requests and service exit reason.

## Authentication and authorization

The proposed lab uses cookie-based sessions.
The proposed implementation keeps session state on the server and sends the browser an opaque session ID.
Students inspect synthetic examples without sharing cookie values.

| Outcome                                                   | Bloom level | Practice and individual check                                                                                                          |
| --------------------------------------------------------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| Distinguish authentication from authorization             | Understand  | Explain why a signed-in teacher may still lack permission to close another teacher's poll.                                             |
| Explain session continuity and HTTP 401 and 403 responses | Understand  | Trace login, session lookup and the access decision. Given the API contract, distinguish missing valid credentials from denied access. |
| Inspect requests and run supplied authorization tests     | Apply       | Show the relevant request and status, then run the owner and non-owner cases.                                                          |
| Identify a violation of an access rule                    | Analyze     | Compare the stated ownership rule with the API response. Explain why hiding a UI control cannot enforce the rule on the server.        |

Lecture comparison — a cookie transports a value and a JWT represents claims.
A cookie can carry either a session identifier or a JWT.
Compare server-side session invalidation with the ability of independent services to validate signed access tokens locally.
Include a revoked role as the example of a claim that can become stale.
Students need no token implementation exercise.

Staging uses HTTP at the VM IP address and port.
Use synthetic data and disposable credentials unique to the lab.
Explain that anyone able to observe the traffic could capture session cookies.
A browser will not send a Secure cookie over plain HTTP to a non-loopback VM address.

## Why staging uses Caddy as a reverse proxy

Caddy can serve a VM IP over HTTPS using an internal certificate authority.
The browser on the laptop must trust the issuer and the certificate must cover the address students use.
A port-only HTTP site does not enable this automatically.
Students reach VMs through the university network.
The course controls neither DNS nor the university CA.
A private network alone provides no guarantee of transport confidentiality.
Keep any persistent TLS identity outside disposable lab volumes.
Avoid asking students to trust a root controlled by a disposable student VM system-wide.
See [Caddy automatic HTTPS](https://caddyserver.com/docs/automatic-https).

Use Caddy to route frontend, API and Swagger requests over HTTP on the university network.
This is a sandbox simplification.
Revisit HTTPS before using real accounts or student data.
See [staging access paths](networking.md#staging-access-paths).

## Proposal — Verify who can close a poll

Retain for [access verification](../competencies/cmp/verify_access_rule.md).
Two signed-in teachers leave the missing-session case open.

Proposed exercise.
Compare two authenticated teachers on the same open poll and demonstrate what a voter can do after each attempt.

### Practise

Use [authorization](../../wiki/access.md#authorization) to predict each result.
Send the supplied requests and show state before and after each action.

### Required capabilities

Verify two teachers’ identities and poll ownership.
After the non-owner’s denied close, accept a separate voter’s change.
After the owner closes, reject another change.
Read back poll state and the voter’s latest choice after each step, distinguishing absence from failed access.
Verify [session isolation](../delivery/full-pilot.md#account-separation).
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

### Constraints

Use the [investigation budget](../constraints/con/investigation_time.md) to limit the case to one poll.
