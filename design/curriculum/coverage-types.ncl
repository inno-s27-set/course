let c = import "../contracts.ncl" in
let r = import "../registry.ncl" in
let ids = fun terms => std.array.map (fun term => term.id) (std.record.values terms) in
let level-ids = fun competency =>
  std.array.flat_map (fun indicator => ids indicator.levels) (std.record.values competency.indicators)
in
let levels = std.array.flat_map level-ids (std.record.values r.competencies) in
let Item = c.choice (ids r.concepts @ ids r.principles @ ids r.tools @ ids r.competencies @ levels) in
let Target = std.contract.any_of [Item, { unresolved | c.text }] in
let Evidence = c.choice ["planned", "authored"] in
let Performance = c.choice ["recognize", "explain", "procedure", "apply", "changed-case", "unknown"] in
let Requirement = {
  item | Target,
  source | c.text,
  reason | c.text,
  performance | Performance,
  scope_id | optional | c.local-id,
  scope | optional | c.text,
}
in
let Point = {
  plan | std.string.Matches "^PLAN-[0-9]{2}$",
  location | c.choice ["lecture", "lab", "quiz", "exam", "software-project", "reading"],
  exercise | optional | c.lab-exercise-id,
  activity | optional | c.local-id,
  operation | optional | c.operation-id,
  check | optional | c.check-ref,
  timing | optional | c.choice ["before-session", "before-lecture", "quiz-start", "before-lab", "entry", "week-end", "unknown"],
  anchor | c.text,
}
in
{
  Assumptions = Array {
    item | Target,
    scope | c.text,
    source | c.text,
  },
  Judgments = {
    entry
      | Array {
        scope_id | c.local-id,
        item | Item,
        scope | c.text,
        source | c.text,
        justification | c.text,
      },
    diagnostics
      | Array {
        scope_id | c.local-id,
        item | Item,
        scope | c.text,
        source | c.text,
        observed | c.text,
      },
    assumptions | Assumptions,
    reviews
      | Array {
        source | c.text,
        evidence | Evidence,
        # Explicit cumulative coverage from course start through this boundary.
        items | optional | Array Item,
        through | Point,
        scope | c.text,
        status | c.choice ["complete", "partial", "unavailable"],
        limits | c.text,
      },
  },
  Dependencies = {
    intrinsic
      | Array {
        item | Item,
        requires | Array Requirement | std.array.NonEmpty,
      },
  },
}
