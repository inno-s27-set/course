{
  title = "Diagnose an unreachable staging endpoint",
  description = m%"
    Explain why the API responds on VM loopback while the laptop cannot connect to the assigned VM address.
    Use the VM’s request to its own assigned address and the running port mapping to test your explanation.
    After the supplied repair, show that all three requests reach the application and the viewer remains private.
  "%,
  teaching = {
    OP-010 = "assume",
    OP-009 = "assume",
    CONCEPT-004 = "practise",
    CONCEPT-005 = "practise",
    PRIN-003 = "practise",
    OP-012 = "practise",
    OP-004 = "practise",
  },
  sections = [
    {
      heading = "Assume",
      text = m%"
        Students can [apply a supplied patch](../../operations/op/OP-010.md) and [deploy the chosen revision](../../operations/op/OP-009.md).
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
      heading = "Required capabilities",
      text = m%"
        - [CAP-006](../../capabilities/cap/CAP-006.md) distinguishes the application from a default proxy page.
        - [CAP-007](../../capabilities/cap/CAP-007.md) exposes the binding and lets students test the correction.
        - [CAP-008](../../capabilities/cap/CAP-008.md) separates the client location from the destination address.
        - [CAP-009](../../capabilities/cap/CAP-009.md) and [CAP-010](../../capabilities/cap/CAP-010.md) let students check application events without publishing the viewer.
        - [CAP-012](../../capabilities/cap/CAP-012.md) identifies the running release after redeployment.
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
