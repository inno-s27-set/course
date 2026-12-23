# Shared teaching plan for an investigation whose exercises are still drafts.
let contracts = import "../contracts.ncl" in
{
  title | contracts.title,
  description | optional | contracts.text,
  instructor | contracts.sections,
  capabilities | contracts.capabilities,
  outcomes | Array contracts.outcome | std.array.NonEmpty,
  activities | Array contracts.activity | std.array.NonEmpty,
}
