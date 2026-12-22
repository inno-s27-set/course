# Shared contract for EX proposals and scheduled lab records.
let shared = import "shared.ncl" in
let Proposal = {
  title | shared.title,
  description | optional | shared.text,
  sections | shared.sections,
  teaching | shared.teaching,
} in
let Lab = {
  title | shared.title,
  description | optional | shared.text,
  sections | optional | shared.sections,
  lab | std.string.Matches "^lab-[0-9]{2}$",
  implementation | shared.choice ["draft", "implemented"],
  directory | optional | shared.text,
  capabilities | std.record.FieldsMatch "^[a-z0-9_-]+$" | { _ : shared.text },
  outcomes | optional | Array shared.outcome,
  activities | Array shared.activity | std.array.NonEmpty,
} in
std.contract.custom (fun label value =>
  std.contract.check (if std.record.has_field "lab" value then Lab else Proposal) label value)
