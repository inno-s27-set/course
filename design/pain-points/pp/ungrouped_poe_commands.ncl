{
  id = "PP:ungrouped_poe_commands",
  key = "ungrouped_poe_commands",
  title = "Poe help left commands ungrouped",
  status = "reported",
  context = "Previous SET",
  observation = "In the previous SET iteration, lab users saw an ungrouped command list in Poe help.",
  impact = m%"
    Commands may have been harder to find.
    No failed lookup or delay is documented.
  "%,
  proposed_solutions = "Upgrade Poe and list all commands.",
} | (import "../pain_point.ncl")
