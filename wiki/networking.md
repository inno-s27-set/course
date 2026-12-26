<!--
This file is generated. Do not edit it directly.
Edit wiki/networking.ncl or its imports instead.
Regenerate with build.py.
-->

# Connecting to a container

<a id="loopback_address"></a>

## Loopback address

A loopback address such as `127.0.0.1` points back into the network environment where the client runs.
The same address in a laptop browser and in a shell on a VM reaches two different places.

> **Example.**
> Run `curl http://127.0.0.1:8080` in an SSH session to reach a service on the VM.
> Run it in a local terminal and the request stays on your laptop.

Worked examples · [A forecast only the VM can reach](examples/unreachable_forecast.md)

<a id="published_port"></a>

## Published port

A published port maps a host address and port to a port in a container.
A port number alone leaves out which host addresses accept traffic.

> **Example.**
> In Compose, `127.0.0.1:8080:80` sends traffic from port 8080 on the host’s loopback interface to port 80 in the container.
> A browser on another machine cannot use that mapping directly, even if the process inside the container listens on all interfaces.

See also · [Loopback address](networking.md#loopback_address)

Worked examples · [A forecast only the VM can reach](examples/unreachable_forecast.md)

<a id="loopback_only_publication"></a>

## A loopback-only publication excludes direct requests to the host IP

When a port is published only on loopback, a direct request to the host’s non-loopback address cannot use that mapping, even from the host itself.

> **Example.**
> Publish `127.0.0.1:8080:80` and send the same request to port 8080 on loopback and on the host’s assigned address.
> If both succeed, look for another mapping or route.
> An SSH tunnel changes the test because its remote end can connect over loopback.

See also · [Published port](networking.md#published_port) · [Loopback address](networking.md#loopback_address)

Worked examples · [A forecast only the VM can reach](examples/unreachable_forecast.md)

## Follow a request through a reverse proxy

Start with the client and its URL.
Check the scheme, host and port, then follow the path the proxy forwards.
A reverse proxy accepts requests and chooses an upstream service by rules such as the host name and path.
On a shared Compose network it can use a service name and internal port.
A laptop typically needs a published address instead.

A failed name lookup occurs before a connection.
A refusal can indicate a missing listener or an active rejection.
Check which process owns the port if startup reports a conflict.
A timeout alone leaves routing and firewall rules open.
An HTTP error means an HTTP component answered.
Compare the method, path, headers, status and body with a matching upstream event to identify it.

Binding to all IPv4 interfaces can expose a service through more networks than intended.
Limit publication to the clients that need it.
A VPN can provide a route while a firewall still blocks a port.
HTTPS with successful certificate validation protects traffic to the verified endpoint.
It cannot tell you which upstream handled the request.

## Reach a private service over SSH

A local forward opens a listener on your laptop.
SSH carries each connection to the VM, which connects to the destination from there.

> **Example.**
> A dashboard listens on VM loopback port 5050.
> From any laptop directory, with a configured [SSH alias](ssh.md) called `lab-vm`, run `ssh -N -L 127.0.0.1:15050:127.0.0.1:5050 lab-vm`.
> While SSH stays connected, open `http://127.0.0.1:15050` on the laptop.
> The first address belongs to the laptop and the second to the VM.
> If the laptop port is busy, choose another free local port and change the browser URL to match.
> If the remote connection is refused, check the listener on the VM.

If the dashboard itself runs in a container, its own loopback reaches that container.
It can reach a database by service name on a shared network without publishing the database port on the VM.

## curl

curl is a command-line client for transferring data over network protocols.
For HTTP, it can send a request and display the response headers and body.

## Worked examples

- [A forecast only the VM can reach](examples/unreachable_forecast.md)

[All concepts](README.md#concepts)
