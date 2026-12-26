# Shared contract for a CMP record. Adoption and exam coverage are independent.
let contracts = import "../contracts.ncl" in
let Cell = std.contract.Sequence [contracts.text, std.string.Matches "^[^|\\r\\n]+$"] in
let Indicator = {
  key | doc "Stable key unique within this competency." | contracts.key,
  action | doc "Short phrase naming the action at all three levels." | contracts.title,
  basic | doc "Perform the familiar action with specified guidance and explain the result." | contracts.text,
  intermediate | doc "Choose and justify a method independently on a changed case." | contracts.text,
  advanced | doc "Adapt the method to an ambiguous or unfamiliar case and explain its limits." | contracts.text,
  evidence | doc "What an observer can inspect to judge this action." | contracts.text,
  support | doc "Which decisions are supplied and what that limits the observer to claiming." | contracts.text,
} in
{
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
  expected_performance
    | doc "What the student can do independently and under what conditions."
    | contracts.text,
  observable_evidence
    | doc "Actions or work products an assessor can observe to judge the performance."
    | contracts.strings | std.array.NonEmpty,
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
}
