# Connecting to a container

<a id="loopback_address"></a>

## Loopback address

A loopback address such as `127.0.0.1` points back into the network environment where the client runs.
The same address in a laptop browser and in a shell on a VM reaches two different places.

Run `curl http://127.0.0.1:8080` in an SSH session to reach a service on the VM. Run it in a local terminal and the request stays on your laptop.

<a id="published_port"></a>

## Published port

A published port maps a host address and port to a port in a container.
A port number alone leaves out which host addresses accept traffic.

In Compose, `127.0.0.1:8080:80` sends traffic from port 8080 on the host’s loopback interface to port 80 in the container. A browser on another machine cannot use that mapping directly.

See also · [Loopback address](networking.md#loopback_address)

[All concepts](README.md#concepts)
