# Networking

Students access staging by VM IP address and port.
The course supplies no staging domain.
Use the scheme specified in the lab.
Domain registration, DNS administration and certificate provisioning are outside the exercise.

## Lecture and lab

Draw the laptop, staging VM and containers separately.
Trace one request from the browser to a published port and then to a listening service.
At each step identify the client, destination and what `localhost` means there.
Compare a loopback-only binding with a binding on all IPv4 interfaces.
Explain the tradeoff between reachability and exposure.
Leave subnet arithmetic, routing protocols, packet layouts, TCP internals and TLS handshakes outside SET.

## Proposed individual checks

| Outcome | Revised Bloom level | Practice and evidence |
| --- | --- | --- |
| Identify client, server, IP address, port and the meaning of localhost | Understand | Label the request path orally with a partner. On a quiz, move the client into a container and select which destination changes. |
| Use SSH to inspect the VM | Apply | Connect and run a provided check. Show the TA which host produced the result. |
| Diagnose an unreachable service or a port conflict | Analyze | Compare local and remote checks with listening sockets. Given changed evidence, select which cause it supports. |
| Interpret HTTP requests and responses | Analyze | Inspect the method, headers, body and status in browser tools. Distinguish a refused connection from an HTTP error in supplied output. |
| Explain DNS and container service discovery | Understand | Compare a Compose service name with the VM address used by the laptop. Identify where a failed lookup occurs. |
| Trace published ports and reverse proxy routing | Analyze | Match an example proxy route to an upstream service and its internal port. Use a supplied configuration excerpt if the deployment has no proxy. |
| Explain VPN access, firewall restrictions and HTTPS guarantees | Understand | Compare reachability, access rules and certificate validation in short scenarios. Identify which claim the supplied evidence supports. |

## Example investigation

Supply a working staging service whose container port 8000 is published only on the VM's loopback address at port 8080.
Give students the intended access rule and their assigned VM address.
The laptop cannot reach the service at that address on port 8080.

1. Check the endpoint from the VM over SSH using its loopback address.
2. Check the same path on the VM's assigned IP from the VM and from the laptop.
3. Inspect the published port mapping and explain why success on loopback leaves external access unverified.
4. Apply the supplied correction for the intended interface and repeat the checks.

For a quiz variant, the VM can reach its assigned IP and the laptop still cannot.
The previous loopback-only explanation no longer fits.
Credit a check of the laptop's network path or access rules.
The observations alone cannot identify a particular firewall or VPN failure.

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
