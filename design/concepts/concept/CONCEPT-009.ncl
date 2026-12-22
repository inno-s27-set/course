{
  key = "composite_key",
  title = "Composite key",
  status = "proposed",
  definition = m%"
    A composite key is a minimal set of two or more columns whose values together identify one row.
    A combination that happens to be unique in a sample needs a uniqueness guarantee to serve as a key.
  "%,
  context = "Lecture Polls",
  example = m%"
    In the [current choices view](../../topics/database.md#worked-example), a voter can appear in several polls and a poll can have many voters.
    The pair identifies one current choice. It can repeat in a history of changes.
  "%,
}
