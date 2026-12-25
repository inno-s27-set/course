# Contract for a review, independent of the weekly schedules it cites.
let c = import "../contracts.ncl" in
let r = import "../registry.ncl" in
let ids = fun terms => std.array.map (fun term => term.id) (std.record.values terms) in
let Item = c.choice (ids r.concepts @ ids r.principles @ ids r.tools @ std.record.values r.competencies) in
let Target = std.contract.any_of [Item, { unresolved | c.text }] in
let Evidence = c.choice ["planned", "authored"] in
let Requirement = {
  item | Target,
  source | c.text,
  reason | c.text,
  performance | c.choice ["recognize", "explain", "procedure", "apply", "changed_case", "unknown"],
}
in
let Point = {
  plan | std.string.Matches "^PLAN-[0-9]{2}$",
  location | c.choice ["lecture", "lab", "quiz", "exam", "software_project", "reading"],
  exercise | optional | c.lab_exercise_id,
  activity | optional | c.local_id,
  operation | optional | std.number.PosNat,
  check | optional | c.local_id,
  outcome | optional | std.string.Matches "^OUT-[0-9]{2}$",
  anchor | c.text,
}
in
let Operation = {
  activity | c.local_id,
  operation | std.number.PosNat,
  ..
}
in
{
  intrinsic | Array {
    item | Item,
    requires | Array Requirement | std.array.NonEmpty,
  },
  operations | Array {
    at | Point | Operation,
    evidence | Evidence,
    support | c.text,
    guidance | c.choice ["guided", "independent", "unknown"],
    requires | Array Requirement | std.array.NonEmpty,
  },
  entry | Array {
    item | Item,
    scope | c.text,
    source | c.text,
    justification | c.text,
  },
  diagnostics | Array {
    item | Item,
    scope | c.text,
    source | c.text,
    observed | c.text,
  },
  assumptions | Array {
    item | Target,
    scope | c.text,
    source | c.text,
  },
  readings | Array {
    assignment | c.text,
    passage | c.text,
    completion | Point,
    evidence | Evidence,
    teaches | Array {
      item | Target,
      role | c.choice ["introduce", "demonstrate"],
    },
    requires | Array Requirement,
  },
  reviews | Array {
    source | c.text,
    evidence | Evidence,
    through | Point,
    scope | c.text,
    status | c.choice ["complete", "partial", "unavailable"],
    limits | c.text,
  },
}
