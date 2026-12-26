# Networking

Student reading and examples in [Connecting to a container](../../wiki/networking.md).
Worked investigation in [A forecast only the VM can reach](../../wiki/examples/unreachable-forecast.md).

Students access staging by VM IP address and port.
The course supplies no staging domain.
Use the scheme specified in the lab.
Domain registration, DNS administration and certificate provisioning are outside the exercise.

## Scope

Draw the laptop, staging VM and containers separately.
Trace one request from the browser to a published port and then to a listening service.
At each step identify the client, destination and what `localhost` means there.
Compare a loopback-only binding with a binding on all IPv4 interfaces.
Explain the tradeoff between reachability and exposure.
Leave subnet arithmetic, routing protocols, packet layouts, TCP internals and TLS handshakes outside SET.

## Worked example

The laptop needs to reach the API directly at the staging VM’s assigned IP on port 8080.
A teammate opens an SSH shell, gets a successful response from `127.0.0.1:8080` and declares the release ready.
Which part of the route did that test cover?

The [loopback address](../../wiki/networking.md#loopback-address) belongs to the VM in that shell.
Caddy forwards the request to the application, where a matching event appears.
Use a direct HTTP connection with no client proxy.
Configure Caddy to route both host addresses to the same upstream.
Keep the method, API path and port fixed and compare three requests.

| Client | Destination on port 8080 | Before the patch  | After the patch   |
| ------ | ------------------------ | ----------------- | ----------------- |
| VM     | VM loopback              | Expected response | Expected response |
| VM     | Assigned VM IP           | No connection     | Expected response |
| Laptop | Assigned VM IP           | No connection     | Expected response |

The second request fails without crossing the laptop’s network path.
The running [port mapping](../../wiki/networking.md#published-port) explains both failures.
Caddy’s only publication is `127.0.0.1:8080:80`, so [neither request to the assigned IP can use it](../../wiki/networking.md#loopback-only-publication).
An empty log view alone would leave several explanations open, including a delayed event.

The patch adds a publication on the assigned VM IP while retaining the loopback mapping.
After redeployment, each response includes the expected poll ID and each request produces a distinct application event.
A generic HTTP 200 from Caddy would establish only that the proxy answered.
The log viewer stays on loopback behind its own SSH tunnel.

What if the VM already gets the expected response at its assigned IP before the patch, but the laptop still times out?
Which explanation can you rule out, and what would you check next?

Practise the comparison in [Trace the unreachable request](plan/PLAN-04/brief.md#exlab-04ex-02).
See the [Week 4 instructor guide](plan/PLAN-04/README.md#instructor-guide) for the prepared checks.

## Proposed individual checks

| Outcome                                                                | Revised Bloom level | Practice and evidence                                                                                                                           |
| ---------------------------------------------------------------------- | ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Identify client, server, IP address, port and the meaning of localhost | Understand          | Label the request path orally with a partner. On a quiz, move the client into a container and select which destination changes.                 |
| Use SSH to inspect the VM                                              | Apply               | Connect and run a provided check. Show the TA which host produced the result.                                                                   |
| Diagnose an unreachable service or a port conflict                     | Analyze             | Compare local and remote checks with listening sockets. Given changed evidence, select which cause it supports.                                 |
| Interpret HTTP requests and responses                                  | Analyze             | Inspect the method, headers, body and status in browser tools. Distinguish a refused connection from an HTTP error in supplied output.          |
| Explain DNS and container service discovery                            | Understand          | Compare a Compose service name with the VM address used by the laptop. Identify where a failed lookup occurs.                                   |
| Trace published ports and reverse proxy routing                        | Analyze             | Match an example proxy route to an upstream service and its internal port. Use a supplied configuration excerpt if the deployment has no proxy. |
| Explain VPN access, firewall restrictions and HTTPS guarantees         | Understand          | Compare reachability, access rules and certificate validation in short scenarios. Identify which claim the supplied evidence supports.          |

## Staging access paths

Use Caddy as the HTTP reverse proxy for the frontend, API and Swagger on the VM IP and port.
Keep administrative and database ports off the university network.

Proposed lab layout with example ports:

- Publish pgAdmin and OpenObserve to VM loopback only.
  From the laptop, run `ssh -N -L 127.0.0.1:15050:127.0.0.1:5050 -L 127.0.0.1:15080:127.0.0.1:5080 student@<vm-ip>`.
  Open `http://127.0.0.1:15050` and `http://127.0.0.1:15080` on the laptop while SSH is connected.
  Adapt the account and ports to the release.
- Keep PostgreSQL on the Compose network.
  Configure pgAdmin to connect using the database service name.
  For terminal access, SSH to the VM and run the supplied psql command inside the database container.
  A host-side client can use VM localhost only if a database listener is exposed there.

Ask which machine each loopback address refers to.
An ordinary remote shell changes where terminal commands execute.
A laptop browser still connects from the laptop unless a port is forwarded.
Inside pgAdmin's container, localhost refers to that container.
