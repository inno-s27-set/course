let r = import "../../registry.ncl" in
{
  title = "Compare a passing run with a running build",
  description = m%"
    Proposed exercise. Decide whether staging serves the revision whose vote test passed. Report the run, checkout and runtime IDs separately.
  "%,
  teaching = {
    "%{r.operations.inspect_workflow_run}" = "practise",
    "%{r.operations.deploy_to_staging}" = "practise",
  },
  sections = [
    {
      heading = "Practise",
      text = m%"
        [Inspect the run](../../operations/op/OP-014.md) for the exact test and commit, then [deploy and verify](../../operations/op/OP-009.md) the selected revision.
      "%,
    },
    {
      heading = "Required capabilities",
      text = m%"
        Compare two successful runs on a student fork. Expose each commit and executed steps so a named test can run in one and be skipped in the other. Advance only the checkout and confirm the service still reports the old build until redeployment, then the new one.
        The [pilot application](../../delivery/full-pilot.md) lacks a running build and vote test.
        Verify the [VM identity probe and fork log access](../../delivery/full-pilot.md#release-comparison) before scheduling.
      "%,
    },
    {
      heading = "Constraints",
      text = m%"
        Use the [investigation budget](../../constraints/con/CON-007.md) to limit the case to one poll.
        Deploy from the assigned VM on the [university network](../../constraints/con/CON-012.md). Keep the workflow independent of VM access.
      "%,
    },
  ],
}
