# Shared contract for EX proposals and scheduled lab records.
let contracts = import "../contracts.ncl" in
let Proposal = {
  title | contracts.title,
  description | optional | contracts.text,
  sections | contracts.sections,
  teaching | optional | contracts.teaching,
} in
let Lab = {
  title | contracts.title,
  description | optional | contracts.text,
  sections | optional | contracts.sections,
  lab | contracts.lab_directory,
  implementation | contracts.choice ["draft", "implemented"],
  directory | optional | contracts.text,
  capabilities | contracts.capabilities,
  outcomes | optional | Array contracts.outcome,
  activities | Array contracts.activity | std.array.NonEmpty,
} in
std.contract.custom (fun label value =>
  std.contract.check (if std.record.has_field "lab" value then Lab else Proposal) label value)
