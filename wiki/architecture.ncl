let r = import "registry.ncl" in
{
  id = "TOPIC:architecture",

  concepts = {
    server = {
      id = "CONCEPT@TOPIC:architecture//server",
      key = "server",
      kind = "concept",
      title = "Server (client-server architecture)",
      definition = "A server is the component that receives requests from a client and provides a service in response.",
      examples = [
        {
          body = m%"
        A browser can send a request to a web server running on the same laptop.
        The browser and web server play different roles even though they share a machine.
      "%
        }
      ],
      related = [r.concepts.infrastructure.server.id],
    },
  },

  article = {
    title = "Client-server architecture",
    sections = [
      concepts.server,
      {
        title = "Read a diagram in both directions",
        introduction = m%"
          Start with the legend.
          An arrow might show a call, a data flow or a dependency.
          Mark the process boundaries before deciding which calls need a network connection.
          In a modular monolith several modules run in the same application process.
        "%,
        examples = [
          {
            body = m%"
          Here arrows show calls.
          The handler, service and repository share one process.

          ```text
          Browser ─HTTP→ [Handler → Service → Repository] ─SQL→ Database
          ```

          The repository reads a temperature.
          The service converts it using a domain rule.
          The handler encodes the result for the browser, which displays it.
          The displayed value can differ from the stored number even when every step works.
        "%
          }
        ],
        body = m%"
          Locate the handler by matching the HTTP method and route.
          Follow the calls that carry the value of interest.
          Predict what each component should return and work back toward the screen.
          Use the same request and record throughout.
          Two adjacent observations that bracket the first disagreement narrow the search to the work between them.
          An unobserved step can still explain the difference.
        "%,
      },
      {
        title = "Separate responsibilities",
        body = m%"
          A small handler can query storage directly, so there are fewer calls to follow.
          Moving the query into a repository and the calculation into a service adds navigation, but lets you test the calculation with supplied rows without starting a web server or database.

          Compare the observed calls with the permitted interactions in the diagram.
          A missing arrow only rules out a call if the diagram claims to show every permitted call at that level.
          If two requirements appear to disagree, look for a single actor, action and state where one permits what the other forbids.
          Ask the people responsible for the policy which rule should change.
        "%,
      },
    ],
  },
}
