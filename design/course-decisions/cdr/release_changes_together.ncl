{
  id = "CDR:release_changes_together",
  key = "release_changes_together",
  title = "Make working source, fault changes and repairs available together",
  status = "Labs and exam",
  introduction = m%"
    Labs and exam, revised 22 December 2026.

    On 20 December we chose to release all exam candidates at the start.
    The same reasoning applies even when students have already read every change.
  "%,
  sections = [
    {
      heading = "Decision and alternatives",
      text = m%"
        Given the [decision to supply competing repairs](evaluate_supplied_repairs.md), should students submit a diagnosis before seeing them?

        A separate diagnosis submission would preserve a record of the student's reasoning before official release.
        It would also add a handoff within the [exam window](../../constraints/con/exam_timetable.md) and could not rule out [sharing or undisclosed assistance](../../assumptions/asm/undisclosed_help.md).

        In every lab and the [individual exam](../../assessment/exam.md#lab-10), let students inspect the working implementation, fault changes and all candidate repairs at any time.
        Trying the investigation before reading a diff is optional practice.
        This leaves students free to test explanations and repairs together and requires only one submission.
        The patches may suggest the cause, so the exam cannot establish that students discovered it unaided.
        Assess how students justify their conclusions and [respond to a changed case](live_defense.md).
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        One handoff reduces submission overhead in [RISK:investigation_timeout](../../risks/risk/investigation_timeout.md) and protects time to demonstrate [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
        It leaves [the shortcut through visible patches](../../risks/risk/revealing_repairs.md) open.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        In the exam pilot, check whether reading a patch lets students satisfy the diagnosis criteria without distinguishing plausible causes.
        If it does, revise the [incident](staff_prepared_incident.md) or the evidence required and repeat the pilot with the patches available.
      "%,
    },
  ],
} | (import "../decision.ncl")
