# Shared contract for a CMP record. Adoption and exam coverage are independent.
let contracts = import "../catalog-contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
# These records generate registry-ids.ncl, so validate against the wiki directly.
let tools = (import "../../wiki/registry.ncl").tools in
let CourseTool =
  std.contract.Sequence [
    contracts.tool-id,
    std.contract.custom (fun _ tool =>
      let parts = std.string.split "//" (std.string.replace "TOOL@TOPIC:" "" tool.id) in
      let topic = std.array.at 0 parts in
      let key = std.array.at 1 parts in
      let canonical = tools."%{topic}"."%{key}" in
      if tool.key == key && std.record.get_or "course-term" false canonical then
        'Ok canonical
      else
        'Error { message = "Expected a wiki tool marked for course use" }
    ),
    contracts.export-id,
  ]
in
let CompetencyLevel = {
  entity-type | [| 'IndicatorLevel |] | default = 'IndicatorLevel,
  id | optional | String,
  tools
    | doc "All wiki tools used together for this performance. Use [] for none."
    | std.contract.Sequence [ Array CourseTool, contracts.unique-refs],
  performance | doc "Conditions, guidance and the action the student performs." | contracts.text,
  evidence | doc "Work an observer can inspect at this level." | contracts.text,
}
in
let rank = { basic = 1, intermediate = 2, advanced = 3 } in
let choices = fun extra => contracts.choice ((std.record.fields rank) @ ["pending"] @ extra) in
let Expectations =
  std.contract.Sequence [
    {
      entry | doc "Proficiency assumed at course start." | choices ["none-required"],
      minimum | doc "Proposed passing threshold for this action." | choices ["no-minimum"],
      target | doc "Proficiency regular instruction aims to develop." | choices [],
    },
    std.contract.from_predicate (fun e =>
      !(std.record.has_field e.minimum rank && std.record.has_field e.target rank)
      || rank."%{e.minimum}" <= rank."%{e.target}"
    ),
  ]
in
let Indicator = {
  entity-type | [| 'Indicator |] | default = 'Indicator,
  id | optional | String,
  action | doc "Short phrase naming the action at all three levels." | contracts.title,
  expectations | Expectations,
  levels
    | std.contract.Sequence [
      {
        basic | CompetencyLevel,
        intermediate | CompetencyLevel,
        advanced | CompetencyLevel,
      },
      std.contract.from_predicate (fun levels =>
        let performances =
          std.array.map
            (fun level => level.performance)
            [levels.basic, levels.intermediate, levels.advanced]
        in
        performances == std.array.dedup performances
      )
    ],
}
in
let Competency = {
  entity-type | [| 'Competency |] | default = 'Competency,
  id
    | doc "Stable course reference in the form CMP:<key>."
    | contracts.competency-id
    = "CMP:%{key}",
  key
    | doc "Registry name and filename stem shared by the Nickel source and its generated page."
    | contracts.key,
  title
    | doc "Short action phrase naming what the student can do."
    | Cell,
  status
    | doc "Whether the course has adopted this competency, independent of exam coverage."
    | contracts.status,
  description
    | doc "The capability shared by the indicators, without a proficiency judgment."
    | contracts.text,
  rationale
    | doc "Why this skill matters in software engineering practice."
    | contracts.text,
  indicators-order
    | doc "Indicator keys in display order. Defaults to alphabetical order."
    | contracts.order indicators
    | default
    = std.record.fields indicators,
  indicators
    | doc "Observable progressions judged separately, keyed by local name."
    | contracts.key-fields
    | { _ : Indicator }
    | std.contract.from_predicate (fun items =>
      let actions = std.array.map (fun indicator => indicator.action) (std.record.values items) in
      actions != [] && actions == std.array.dedup actions
    ),
}
in
std.contract.Sequence [
  Competency,
  std.contract.custom (fun _ cmp =>
    # Merge only IDs so the field contracts still reject conflicting tags on registry records.
    let identities =
      std.record.map
        (fun key indicator =>
          let path = "%{cmp.id}//%{key}" in
          {
            id = "IND@%{path}",
            levels = std.record.map (fun name _ => { id = "LVL@%{path}/%{name}" }) indicator.levels,
          }
        )
        cmp.indicators
    in
    'Ok (cmp & { indicators = identities })
  ),
]
