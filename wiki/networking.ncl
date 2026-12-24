fun r => {
  title = "Connecting to a container",
  sections = [
    {
      key = "loopback_address", kind = "concept", course_id = "CONCEPT-004",
      title = "Loopback address",
      definition = m%"
        A loopback address such as `127.0.0.1` points back into the network environment where the client runs.
        The same address in a laptop browser and in a shell on a VM reaches two different places.
      "%,
      example = "Run `curl http://127.0.0.1:8080` in an SSH session to reach a service on the VM. Run it in a local terminal and the request stays on your laptop.",
    },
    {
      key = "published_port", kind = "concept", course_id = "CONCEPT-005",
      title = "Published port",
      definition = m%"
        A published port maps a host address and port to a port in a container.
        A port number alone leaves out which host addresses accept traffic.
      "%,
      example = "In Compose, `127.0.0.1:8080:80` sends traffic from port 8080 on the host’s loopback interface to port 80 in the container. A browser on another machine cannot use that mapping directly.",
      related = [r.concepts.networking.loopback_address],
    },
  ],
}
