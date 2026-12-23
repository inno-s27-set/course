{
  key = "psql",
  kind = "CLI",
  status = "proposed",
  title = "psql",
  group = "lab",
  order = 7,
  setup = m%"
    Staff provide a connection command for a seeded database and a read-only account.
  "%,
  example = m%"
    [OP-001 · Execute a read-only SQL query](../../operations/op/OP-001.md)

    In the connected session, paste the supplied SELECT statement and terminate it with a semicolon.
    Check the database name and filters before treating an empty result as evidence of a missing vote.
  "%,
}
