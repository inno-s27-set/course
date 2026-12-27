let terms = (import "contracts.ncl").terms in
let r = import "registry.ncl" in
{
  id = "TOPIC:networking",

  concepts | terms id = {
    loopback-address = {
      kind = "concept",
      course-term = true,
      title = "Loopback address",
      definition = m%"
        A loopback address such as `127.0.0.1` points back into the network environment where the client runs.
        The same address in a laptop browser and in a shell on a VM reaches two different places.
      "%,
      examples = [
        {
          body = m%"
        Run `curl http://127.0.0.1:8080` in an SSH session to reach a service on the VM.
        Run it in a local terminal and the request stays on your laptop.
      "%
        }
      ],
    },
    published-port = {
      kind = "concept",
      course-term = true,
      title = "Published port",
      definition = m%"
        A published port maps a host address and port to a port in a container.
        A port number alone leaves out which host addresses accept traffic.
      "%,
      examples = [
        {
          body = m%"
        In Compose, `127.0.0.1:8080:80` sends traffic from port 8080 on the host’s loopback interface to port 80 in the container.
        A browser on another machine cannot use that mapping directly, even if the process inside the container listens on all interfaces.
      "%
        }
      ],
      related = [r.concepts.networking.loopback-address.id],
    },
  },

  principles | terms id = {
    loopback-only-publication = {
      prerequisites = [
        {
          item = concepts.loopback-address.id,
          performance = "explain",
          reason = "Whether the destination is local depends on where the client runs.",
          source = "wiki/networking.md#loopback-only-publication",
        },
        {
          item = concepts.published-port.id,
          performance = "explain",
          reason = "The host address of the publication determines which direct requests can use it.",
          source = "wiki/networking.md#loopback-only-publication",
        },
      ],
      kind = "principle",
      course-term = true,
      title = "A loopback-only publication excludes direct requests to the host IP",
      definition = "When a port is published only on loopback, a direct request to the host’s non-loopback address cannot use that mapping, even from the host itself.",
      examples = [
        {
          body = m%"
        Publish `127.0.0.1:8080:80` and send the same request to port 8080 on loopback and on the host’s assigned address.
        If both succeed, look for another mapping or route.
        An SSH tunnel changes the test because its remote end can connect over loopback.
      "%
        }
      ],
      related = [r.concepts.networking.published-port.id, r.concepts.networking.loopback-address.id],
    },
  },

  tools | terms id = {
    curl = {
      kind = "tool",
      course-term = true,
      title = "curl",
      definition = m%"
        curl is a command-line client for transferring data over network protocols.
        For HTTP, it can send a request and display the response headers and body.
      "%,
    },
  },

  article = {
    title = "Connecting to a container",
    sections = [
      concepts.loopback-address,
      concepts.published-port,
      principles.loopback-only-publication,
      {
        title = "Follow a request through a reverse proxy",
        body = m%"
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
        "%,
      },
      {
        title = "Reach a private service over SSH",
        introduction = m%"
          A local forward opens a listener on your laptop.
          SSH carries each connection to the VM, which connects to the destination from there.
        "%,
        examples = [
          {
            body = m%"
          A dashboard listens on VM loopback port 5050.
          From any laptop directory, with a configured [SSH alias](ssh.md) called `lab-vm`, run `ssh -N -L 127.0.0.1:15050:127.0.0.1:5050 lab-vm`.
          While SSH stays connected, open `http://127.0.0.1:15050` on the laptop.
          The first address belongs to the laptop and the second to the VM.
          If the laptop port is busy, choose another free local port and change the browser URL to match.
          If the remote connection is refused, check the listener on the VM.
        "%
          }
        ],
        body = m%"
          If the dashboard itself runs in a container, its own loopback reaches that container.
          It can reach a database by service name on a shared network without publishing the database port on the VM.
        "%,
      },
      tools.curl,
    ],
  },
}
