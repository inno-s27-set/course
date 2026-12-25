let r = import "registry.ncl" in
{
  id = "TOPIC:infrastructure",

  concepts = {
    server = {
      id = "CONCEPT@TOPIC:infrastructure//server",
      key = "server",
      kind = "concept",
      title = "Server (machine)",
      definition = "A server is a physical or virtual machine that hosts services for other programs or users.",
      examples = [
        {
          body = m%"
        One VM can host both a web server and a database server.
        Here one machine runs two services.
      "%
        }
      ],
      related = [r.concepts.architecture.server.id],
    },
  },

  article = {
    title = "Machines that host services",
    sections = [
      concepts.server,
    ],
  },
}
