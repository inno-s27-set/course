{
  title = "Diagnose an unreachable staging endpoint",
  description = m%"
    Explain why the API responds on VM loopback while the laptop cannot connect to the assigned VM address.
    Use the VM’s request to its own assigned address and the running port mapping to test your explanation.
    After the supplied repair, show that all three requests reach the application and the viewer remains private.
  "%,
  lab = "lab-04",
  implementation = "draft",
  capabilities = {
    response = "Serve a known poll ID on one read-only path through Caddy. A fixed body suffices. Exclude writes, database access and login. A default proxy page must fail the check.",
    binding = "Inspect the running loopback-only publication on VM port 8080. Add the assigned IP and redeploy, preserving loopback, upstream route, application code and poll data.",
    requests = "Bypass proxies and forwarding. Keep method, path and port fixed. VM loopback succeeds. VM and laptop requests to the assigned IP fail to connect before repair. All three return the poll after repair. Separate connection failure from HTTP status.",
    events = "Isolate the student’s application and path in OpenObserve. Match successive successful requests to distinct events by time, path and status. Allow for ingestion delay and repeat a successful control before interpreting silence.",
    viewer = "Refresh the viewer through SSH while probing the application directly. Verify the viewer binds only to VM loopback before and after redeployment.",
    revision = "Advance only the checkout to the binding patch. The loopback probe must still identify the old build until redeployment, then the patched commit. A missing embedded ID leaves identity unresolved.",
  },
  outcomes = [
    {
      id = "W4-02",
      targets = ["CMP-013", "CMP-002"],
      rationale = "The VM request to its own assigned IP isolates the destination change. The prepared probes leave independent probe selection untested.",
      level = "Analyze",
      requires = ["W4-01"],
      items = ["CONCEPT-004", "CONCEPT-005", "PRIN-003", "OP-012", "OP-004"],
      action = "Locate the failed hop, apply the binding correction and verify the route from both hosts.",
      criterion = "Explain all three results using the running binding. Show the expected laptop response and fresh application events after repair.",
      limit = "Use the supplied route and patch. A missing event alone cannot locate the failure.",
    },
  ],
  activities = [
    {
      id = "probe",
      supplied = ["Host-labelled curl commands, known poll ID, diagram and filtered viewer"],
      decisions = ["Which destination should fail from each host?", "Can a missing event locate the failed hop?"],
      results = ["Only VM loopback returns the poll and a fresh event. Both assigned-address attempts fail to connect. The publication excludes that address."],
      minutes = 35,
      outcomes = ["W4-02"],
      teaching = {
        OP-015 = "assume",
        CONCEPT-004 = "guided",
        CONCEPT-005 = "guided",
        PRIN-003 = "guided",
        OP-012 = "guided",
        OP-004 = "guided",
      },
      task = "Open OpenObserve through the SSH tunnel. From the VM, use curl against loopback. Verify the poll ID and match the response to a new event by time, path and status. Predict and try the assigned VM IP from the VM, then the laptop. Refresh after each attempt. Identify the running container and inspect the published address and Caddy route to explain the two failures.",
      support = "If several events match, pause other traffic and repeat the request in a fresh time window. If the control event is missing, check the stream, filters, time window and ingestion delay. Repeat the successful control before interpreting silence.",
    },
    {
      id = "retest",
      requires = ["probe"],
      supplied = ["Binding patch, deployment and identity probes"],
      decisions = ["Which observations verify the route and private viewer?", "What would a laptop-only failure leave unresolved?"],
      results = ["Both bindings reach the unchanged upstream. Three direct responses match three distinct events. The viewer stays on loopback."],
      minutes = 30,
      outcomes = ["W4-02"],
      teaching = {
        OP-010 = "assume",
        OP-009 = "assume",
        CONCEPT-005 = "guided",
        OP-012 = "guided",
        OP-004 = "guided",
      },
      task = "Apply the patch and redeploy. Compare the running revision with the intended release again. Verify both publications and the unchanged upstream. Repeat all three requests one at a time. Verify the poll ID each time and match each response to a distinct new application event. Check the viewer still binds only to loopback.",
      support = "If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules. The results alone cannot identify a particular firewall or VPN fault.",
    },
  ],
  sections = [
    {
      heading = "Assume",
      text = m%"
        Students can [inspect the running container](../../operations/op/OP-015.md), [apply a supplied patch](../../operations/op/OP-010.md) and [deploy the chosen revision](../../operations/op/OP-009.md).
      "%,
    },
    {
      heading = "Practise",
      text = m%"
        Identify whose [loopback](../../concepts/concept/CONCEPT-004.md) each client uses.
        Read the [published port](../../concepts/concept/CONCEPT-005.md) and [predict which requests can use it](../../principles/prin/PRIN-003.md).
        [Send each request](../../operations/op/OP-012.md) and [match successful requests to events](../../operations/op/OP-004.md).
      "%,
    },
    {
      heading = "Constraints",
      text = m%"
        Use the assigned VM from [inside the university network](../../constraints/con/CON-012.md).
        Supply host-labelled commands and a prepared log view to fit the [investigation budget](../../constraints/con/CON-007.md).
      "%,
    },
  ],
}
