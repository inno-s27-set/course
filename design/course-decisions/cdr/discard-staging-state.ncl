{
  key = "discard-staging-state",
  title = "Treat staging data as disposable after confirming the result",
  status = "Current VM lifecycle",
  introduction = m%"
    Before clearing a lab’s artifacts, confirm that its assessment result is recorded outside the [staging VM](../../constraints/con/staging-vm-resources.md).
    If confirmation is unavailable, retain the stopped project and its data.
  "%,
  sections = [
    {
      heading = "Why release the resources?",
      text = m%"
        Keeping every deployment would simplify a later inspection but consume resources and risk starting a new lab with an earlier database.
        The [VM lifecycle](../../delivery/lab-lifecycle.md#vm-lifecycle) lets students start again from [pinned inputs](pin-lab-dependencies.md), configuration and seed data.
        A student may need to redeploy for [reassessment](../../assessment/assessment.md#lab-resubmissions-for-an-overall-shortfall).
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Rehearse a switch between labs with a missing result and then with a confirmed one.
        If staff cannot recover the assessment evidence or reproduce the required state for a resubmission, review what must be retained before cleanup.
      "%,
    },
  ],
} | (import "../decision.ncl")
