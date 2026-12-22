{
  title = "Diagnose a lost vote and verify the repair",
  lab = "lab-03",
  implementation = "draft",
  capabilities = {
    lookup = "Save a distinctive vote and read the latest choice by poll and voter after each intervention. Distinguish successful absence from an access error with no value. Supply probes without exposing SQL, schema or accounts.",
    restart = "After recovery, restart only PostgreSQL. Its uptime resets with the same ID. After readiness (31, Ada) still returns A. Application ID and uptime continue.",
    replace = "Replace only PostgreSQL with the same configuration and a fresh writable layer. Only its ID changes and its uptime resets. After readiness (31, Ada) is absent. A separate unavailable-storage probe for the same key fails without changing the project.",
    path = "Expose effective PostgreSQL writes at /data, initially uncovered even by implicit volumes. Inspect the project’s records source at /backup. Patch it to /data and recreate PostgreSQL. The discarded vote stays absent locally.",
    retain = "Save B for Ada in poll 32 locally, then repeat the full repaired comparison on independent staging. After database replacement with records at /data, verify B and the same source. With empty spare at /data verify absence, then reattach records and retrieve B. Each replacement changes the database ID and resets its uptime while application ID and uptime continue.",
  },
  outcomes = [
    {
      id = "W3-02",
      targets = ["CMP-012", "CMP-003"],
      rationale = "Matching the same record to a storage path tests the diagnosis. The supplied lookup and patch leave independent query selection and repair untested.",
      level = "Analyze",
      requires = ["W3-01"],
      items = ["CONCEPT-001", "CONCEPT-002", "PRIN-001", "PRIN-002", "OP-015"],
      action = "Compare database restart and replacement, correct the mount and explain the result.",
      criterion = "Use container IDs and mount paths to explain the lost vote and predict when a fresh one survives.",
      limit = "Apply the supplied patch. No volume recovery or Compose authoring.",
    },
  ],
  activities = [
    {
      id = "compare",
      supplied = ["Keyed lookup, restart and replacement commands, effective data directory and failed-access control"],
      decisions = ["Which ID must change?", "Does the mount cover the write?", "Did a lookup succeed with no record or fail to reach storage?"],
      results = ["Restart preserves the vote. Replacement changes the database ID and loses the vote outside the mount. Failed access cannot establish absence."],
      minutes = 35,
      outcomes = ["W3-02"],
      teaching = {
        CONCEPT-001 = "guided",
        CONCEPT-002 = "guided",
        PRIN-001 = "guided",
        OP-015 = "guided",
      },
      task = "Predict what survives each test. Restart the database, then replace it. Compare IDs and look up the same vote after each step. Inspect the mounts and trace the write to `/data` outside the mount at `/backup`. Compare the successful empty result with the supplied failed lookup.",
      support = "Supply the replacement command. Ask why a successful restart test concealed the missing mount.",
    },
    {
      id = "repair",
      requires = ["compare"],
      supplied = ["Git patch, staging procedure, replacement and volume controls"],
      decisions = ["Which fresh vote would test the repair?", "Would a new volume at the same destination show that vote?"],
      results = ["In each environment the fresh vote follows the original source across replacement. A different empty source hides it. Reattaching the first volume reveals it again."],
      minutes = 50,
      outcomes = ["W3-02"],
      teaching = {
        CONCEPT-002 = "guided",
        PRIN-002 = "guided",
        OP-015 = "guided",
        OP-010 = "assume",
        OP-009 = "assume",
      },
      task = "Apply the supplied patch mounting `records` at `/data` and check the Git diff. Save a fresh vote locally, replace only the database and verify the same record and volume. Predict the result with an empty volume, change the source and reattach the first one. Use `./lab deploy`, verify the patched staging revision and repeat both tests with a fresh staging vote. Explain what automatic cleanup retains.",
      support = "Provide the staging procedure. Compare mount source and destination before and after replacement. The patch cannot restore discarded data.",
    },
  ],
  sections = [
    {
      heading = "Starting situation",
      text = m%"
        A vote in a disposable database survives a restart but disappears when the database container is replaced.
        A named volume is attached. The database may be writing elsewhere.
      "%,
    },
    {
      heading = "Goal",
      text = m%"
        Explain the loss and verify a mount repair locally and on staging.
      "%,
    },
    {
      heading = "Decisions",
      text = m%"
        Which observations distinguish a restart from a replacement and a missing vote from a failed lookup?
        Which storage location receives the write? Predict what each intervention will preserve.
        Decide how to test the repair when the original vote is already gone.
      "%,
    },
    {
      heading = "Observable result",
      text = m%"
        Show the same key and value before and after restart, then a successful lookup with no matching vote after replacement.
        Use container IDs and mount destinations to show that the original data directory lay in the discarded writable layer.
        In each environment, save a fresh vote after the patch. Show that the database container ID changes on replacement while the volume source and vote stay the same.
        Explain why correcting the mount cannot recover the original vote.
      "%,
    },
    {
      heading = "Assume",
      text = m%"
        Students can [apply a supplied patch](../../operations/op/OP-010.md) and [deploy a revision](../../operations/op/OP-009.md).
        No storage concept or principle is assumed.
      "%,
    },
    {
      heading = "Practise",
      text = m%"
        [Inspect the container](../../operations/op/OP-015.md) to distinguish its [writable layer](../../concepts/concept/CONCEPT-001.md) from a [named volume](../../concepts/concept/CONCEPT-002.md).
        Predict what [restart preserves](../../principles/prin/PRIN-001.md) and when [replacement can reuse mounted data](../../principles/prin/PRIN-002.md).
      "%,
    },
    {
      heading = "Constraints",
      text = m%"
        Rehearse on [student laptops](../../constraints/con/CON-010.md) and a [two-CPU, 4 GB staging VM](../../constraints/con/CON-011.md) on the [university network](../../constraints/con/CON-012.md).
        Use a familiar record whose expected value students can predict [without learning another workflow](../../constraints/con/CON-004.md).
        Keep the lookup and mount change small enough to perform [without AI](../../constraints/con/CON-018.md) within the [investigation budget](../../constraints/con/CON-007.md).
      "%,
    },
    {
      heading = "Changed case",
      text = m%"
        Attach a fresh empty volume at the corrected destination while retaining the original volume.
        Predict the lookup result and use the volume source to explain why an absent vote here need not mean the write was lost.
      "%,
    },
  ],
}
