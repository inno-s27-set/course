# Shared contract for a CMP record. Adoption and exam coverage are independent.
let contracts = import "../contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
let Level = {
  performance | doc "Conditions, guidance and the action the student performs." | contracts.text,
  evidence | doc "Work an observer can inspect at this level." | contracts.text,
} in
let rank = { basic = 1, intermediate = 2, advanced = 3 } in
let choices = fun extra => contracts.choice ((std.record.fields rank) @ ["pending"] @ extra) in
let Expectations = std.contract.Sequence [
  {
    entry | doc "Proficiency assumed at course start." | choices ["none_required"],
    minimum | doc "Proposed passing threshold for this action." | choices ["no_minimum"],
    target | doc "Proficiency regular instruction aims to develop." | choices [],
  },
  std.contract.from_predicate (fun e =>
    !(std.record.has_field e.minimum rank && std.record.has_field e.target rank)
      || rank."%{e.minimum}" <= rank."%{e.target}"
  ),
] in
let Indicator = {
  key | doc "Stable key unique within this competency." | contracts.key,
  action | doc "Short phrase naming the action at all three levels." | contracts.title,
  expectations | Expectations,
  levels | {
    basic | Level,
    intermediate | Level,
    advanced | Level,
  },
} in
# Accept exactly one complete format during the migration.
let format = std.contract.from_predicate (fun cmp =>
  let has = fun field => std.record.has_field field cmp in
  let migrated = has "indicators" in
  (has "description" == migrated)
    && (has "expected_performance" != migrated)
    && (has "observable_evidence" != migrated)
) in
std.contract.Sequence [format, {
  id
    | doc "Stable course reference in the form CMP:<key>."
    | contracts.competency_id,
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
    | optional | contracts.text,
  expected_performance | optional | contracts.text,
  rationale
    | doc "Why this skill matters in software engineering practice."
    | contracts.text,
  observable_evidence | optional | contracts.strings | std.array.NonEmpty,
  indicators
    | doc "Observable progressions judged separately. Omit until this competency is migrated."
    | optional | Array Indicator | std.array.NonEmpty
    | std.contract.from_predicate (fun xs =>
      let keys = std.array.map (fun indicator => indicator.key) xs in
      keys == std.array.dedup keys
    ),
}]
