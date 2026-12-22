{
  key = "published_port",
  title = "Published port",
  status = "proposed",
  definition = m%"
    A published port maps a host address and port to a port in a container.
    A port number alone leaves out which host addresses accept traffic.
  "%,
  example = m%"
    In the [staging example](../../topics/networking.md#worked-example), `127.0.0.1:8080:80` publishes container port 80 on the VM’s [loopback](CONCEPT-004.md) port 8080.
    The laptop needs a mapping on the VM address it can reach, even if the server inside the container already listens on all interfaces.
  "%,
}
