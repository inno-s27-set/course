{
  id = "PP:missing_architecture_examples",
  key = "missing_architecture_examples",
  title = "Students lacked examples of documented architecture",
  status = "reported",
  context = "Software Project",
  observation = "Software Project students had not seen an example of documented architecture and architecture decision records (ADRs).",
  impact = m%"
    They lacked a reference for documenting decisions.
    Their own documentation and prior SET participation are unknown.
  "%,
  proposed_solutions = "Document the architecture in a README and ADRs and link to them during Software Project.",
  source = m%"
    [Retrospective](../README.md#source-and-scope), entry 07 at line 468, reviewed 2026-12-21.
    The event date and prevalence are unknown.
  "%,
} | (import "../pain_point.ncl")
