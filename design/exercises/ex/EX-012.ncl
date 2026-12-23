let r = import "../../registry.ncl" in
{
  title = "Separate a poll filter fault from a tally fault",
  description = m%"
    Unscheduled Lab 07 draft. See the [pilot gaps](../week-7.md#what-the-pilot-leaves-open) before implementing the sequential repairs.
  "%,
  teaching = {
    "%{r.operations.apply_patch}" = "assume",
    "%{r.operations.find_request_in_logs}" = "practise",
    "%{r.operations.find_call}" = "practise",
    "%{r.operations.execute_read_only_query}" = "practise",
    "%{r.operations.inspect_at_breakpoint}" = "practise",
    "%{r.operations.run_test}" = "practise",
    "%{r.operations.deploy_to_staging}" = "practise",
  },
  sections = [
    {
      heading = "Starting situation",
      text = m%"
        Two voters chose A and one switched to B. The same voter has an A in another poll.
        The closed target poll reports three A and zero B. Each voter’s latest choice counts once per poll.
      "%,
    },
    {
      heading = "Goal",
      text = m%"
        Find where the extra row enters the result and where a correct choice is credited to the wrong option. Verify each repair separately.
      "%,
    },
    {
      heading = "Decisions",
      text = m%"
        Which returned row violates the requested scope? Once the total is right, what observation would distinguish a lost choice from a calculation error?
        Predict both counts before stepping through the calculation. Decide whether the running revision matches the one tested.
      "%,
    },
    {
      heading = "Observable result",
      text = m%"
        Match the request to the foreign row and the missing predicate.
        After the filter repair, show only A and B as inputs but 2/0 as output. Identify the increment that credits B to A.
        After the tally repair, repeat the switch from a fresh seed and show 1/1 with the other poll still at 1/0.
      "%,
    },
    {
      heading = "Assume",
      text = m%"
        Students can [apply a supplied patch](../../operations/op/OP-010.md), inspect its diff and read current choices by poll and voter.
      "%,
    },
    {
      heading = "Practise",
      text = m%"
        [Match the request to an event](../../operations/op/OP-004.md) and [find the query](../../operations/op/OP-007.md).
        Compare [grouped rows](../../operations/op/OP-001.md) with [the calculation](../../operations/op/OP-003.md).
        [Run the supplied tests](../../operations/op/OP-008.md) and [verify each deployment](../../operations/op/OP-009.md).
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        - Match each fresh request to a distinct event and the poll IDs and choices returned by the repository.
        - Reset two voters and a second poll sharing one voter. After a switch, check one current choice per voter and the unchanged control poll in a separate read-only session.
        - Repeat the same local input before and after each patch. Inspect the caller, arguments, branch and returned counts.
        - Advance the checkout alone and verify the old build still serves requests. Check the new running ID after each deployment.
      "%,
    },
    {
      heading = "Constraints",
      text = m%"
        Fit the [investigation budget](../../constraints/con/CON-007.md) by supplying the seed, tests and two separate patches.
        Keep breakpoints local so staging stays available.
      "%,
    },
    {
      heading = "Changed case",
      text = m%"
        The page still shows 3/0 after the filter test passes. Compare the running revision and a fresh event with the tested build before deciding whether to revisit the query.
      "%,
    },
  ],
}
