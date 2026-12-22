{
  title = "Diagnose a lost vote and verify the repair",
  teaching = {
    OP-010 = "assume",
    OP-015 = "practise",
    CONCEPT-001 = "practise",
    CONCEPT-002 = "practise",
    PRIN-001 = "practise",
    PRIN-002 = "practise",
  },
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
        Students can [apply a supplied patch](../../operations/op/OP-010.md).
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
      heading = "Required capabilities",
      text = m%"
        - [CAP-001](../../capabilities/cap/CAP-001.md) supports repeated lookups by stable key and distinguishes absence from a failed request.
        - [CAP-002](../../capabilities/cap/CAP-002.md) and [CAP-003](../../capabilities/cap/CAP-003.md) allow restart with the same ID and replacement with a new ID while leaving other services and named volumes intact.
        - [CAP-004](../../capabilities/cap/CAP-004.md) shows why the original mount misses the write.
        - [CAP-005](../../capabilities/cap/CAP-005.md) lets students test the repair and predict the effect of changing the volume.
      "%,
    },
    {
      heading = "Constraints",
      text = m%"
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
