{
  title = "Diagnose an unreachable staging endpoint",
  description = m%"
    Explain why the API responds on VM loopback while the laptop cannot connect to the assigned VM address.
    Use the VM’s request to its own assigned address and the running port mapping to test your explanation.
    After the supplied repair, show that all three requests reach the application and the viewer remains private.
  "%,
  lab = "lab-04",
  implementation = "draft",
  sections = [
    {
      heading = "Assume",
      text = m%"
        Students can inspect the running container, apply a supplied patch and deploy the chosen revision.
      "%,
    },
    {
      heading = "Practise",
      text = m%"
        Identify whose [loopback](../../concepts/concept/CONCEPT-004.md) each client uses.
        Read the [published port](../../concepts/concept/CONCEPT-005.md) and [predict which requests can use it](../../principles/prin/PRIN-003.md).
        Send each request and match successful requests to events.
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
} & (import "../../../labs/lab-04/lab/investigation.ncl")
