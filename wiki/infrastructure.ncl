fun r => {
  title = "Machines that host services",
  sections = [
    {
      key = "server", kind = "concept",
      title = "Server (machine)",
      definition = "A server is a physical or virtual machine that hosts services for other programs or users.",
      examples = [{body = "One VM can host both a web server and a database server. Here one machine runs two services."}],
      related = [r.concepts.architecture.server],
    },
  ],
}
