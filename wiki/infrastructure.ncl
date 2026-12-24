fun r => {
  title = "Machines that host services",
  sections = [
    {
      id = "CONCEPT/infrastructure/server",
      key = "server", kind = "concept",
      title = "Server (machine)",
      definition = "A server is a physical or virtual machine that hosts services for other programs or users.",
      examples = [{body = "One VM can host both a web server and a database server. Here one machine runs two services."}],
      related = [r.concepts.architecture.server.id],
    },
  ],
}
