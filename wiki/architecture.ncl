fun r => {
  title = "Client-server architecture",
  sections = [
    {
      key = "server", kind = "concept",
      title = "Server (client-server architecture)",
      definition = "A server is the component that receives requests from a client and provides a service in response.",
      examples = [{body = "A browser can send a request to a web server running on the same laptop. The browser and web server play different roles even though they share a machine."}],
      related = [r.concepts.infrastructure.server],
    },
  ],
}
