# Shared contract for a CMP record. Adoption and exam coverage are independent.
let contracts = import "../contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
let Level = {
  performance | doc "Conditions, guidance and the action the student performs." | contracts.text,
  evidence | doc "Work an observer can inspect at this level." | contracts.text,
} in
let Indicator = {
  key | doc "Stable key unique within this competency." | contracts.key,
  action | doc "Short phrase naming the action at all three levels." | contracts.title,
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
  observable_evidence | optional | contracts.strings | std.array.NonEmpty,
  indicators
    | doc "Observable progressions judged separately. Omit until this competency is migrated."
    | optional | Array Indicator | std.array.NonEmpty
    | std.contract.from_predicate (fun xs =>
      let keys = std.array.map (fun indicator => indicator.key) xs in
      keys == std.array.dedup keys
    ),
  evidence_notes
    | doc "Clarifications about how to interpret the evidence or what it cannot establish."
    | optional | contracts.text,
  lab_practice
    | doc "A concrete lab task in which students practise the skill."
    | contracts.text,
  exam
    | doc "How the exam pilot assesses this competency and what counts toward passing."
    | {
      coverage
        | doc "Whether the exam pilot requires, partially covers or does not require this skill."
        | contracts.choice ["Required", "Partial", "Not required"],
      summary
        | doc "Short description of the skill or evidence shown in the index’s exam pilot column."
        | Cell,
      individual_evidence
        | doc "What one student submits or demonstrates, or could demonstrate if the skill is outside the pilot."
        | contracts.text,
      minimum
        | doc "What the student must show to pass, or why this skill has no separate passing minimum."
        | contracts.text,
      area
        | doc "Grading area for the proposed minimum. Include only when coverage is Required."
        | optional | contracts.choice ["Investigation", "Evaluation"],
    }
    | std.contract.from_predicate (fun e =>
      (e.coverage == "Required") == std.record.has_field "area" e
    ),
  dependencies
    | doc "Prior competencies or knowledge the student draws on to perform this task."
    | contracts.text,
  permitted_support
    | doc "Resources, guidance and supplied materials allowed during independent work."
    | contracts.text,
  rationale
    | doc "Why this skill matters in software engineering practice."
    | contracts.text,
}]
