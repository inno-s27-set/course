{
  id = "RISK:agent_file_access",
  key = "agent_file_access",
  title = "An optional agent can change personal files",
  status = "open",
  iteration = "S27",
  owner = "Safety owner unassigned",
  likelihood = "medium",
  impact = "high",
  event = "Outside labs and exams, an agent with broad laptop permissions could delete unrelated work or disclose personal data.",
  likelihood_reason = "The [laptop warning](../../pain-points/README.md#risk-review) identifies possible access on [CON:personal_laptops](../../constraints/con/personal_laptops.md) machines but reports no incident.",
  impact_reason = m%"
    Even one student could suffer irreversible loss.
    The [CON:ai_assistance](../../constraints/con/ai_assistance.md) prohibition during assessed sessions leaves optional work outside them exposed.
  "%,
  review_trigger = m%"
    Review before recommending any optional tool and on permission changes.
    Stop if a disposable test file outside the workspace is readable or writable.
  "%,
  prevention = m%"
    Keep agents out of required work.
    For optional demonstrations use an isolated disposable account without personal mounts or credentials.
  "%,
  contingency = m%"
    Stop use, revoke access, notify the designated incident contact and seek restoration from an independent backup.
    Omit the demonstration if isolation is unavailable.
  "%,
  verification = "Test denied reads and writes against dummy files and rehearse restoration and the no-VM path without real student data.",
  remaining_exposure = "Personal configurations can differ and recovery cannot undo disclosure.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-92.
  "%,
} | (import "../risk.ncl")
