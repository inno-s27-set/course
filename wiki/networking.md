# Connecting to a container

<a id="loopback_address"></a>

## Loopback address

A loopback address such as `127.0.0.1` points back into the network environment where the client runs.
The same address in a laptop browser and in a shell on a VM reaches two different places.

> **Example.** Run `curl http://127.0.0.1:8080` in an SSH session to reach a service on the VM. Run it in a local terminal and the request stays on your laptop.

<a id="published_port"></a>

## Published port

A published port maps a host address and port to a port in a container.
A port number alone leaves out which host addresses accept traffic.

> **Example.** In Compose, `127.0.0.1:8080:80` sends traffic from port 8080 on the host’s loopback interface to port 80 in the container. A browser on another machine cannot use that mapping directly.

See also · [Loopback address](networking.md#loopback_address)

<a id="loopback_only_publication"></a>

## A loopback-only publication excludes direct requests to the host IP

When a port is published only on loopback, a direct request to the host’s non-loopback address cannot use that mapping, even from the host itself.

> **Example.** Publish `127.0.0.1:8080:80` and send the same request to port 8080 on loopback and on the host’s assigned address. If both succeed, look for another mapping or route. An SSH tunnel changes the test because its remote end can connect over loopback.

See also · [Published port](networking.md#published_port) · [Loopback address](networking.md#loopback_address)

[All concepts](README.md#concepts)
