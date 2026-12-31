let contracts = import "../contracts.ncl" in
let Question =
  contracts.quiz-question
  & {
    id | std.string.Matches "^CHECK@QUIZ-[0-9]{2}//[a-z][a-z0-9-]*$",
    kind = 'Quiz,
    week | std.number.PosNat,
    competency | contracts.competency-ref,
    level | contracts.text,
    sampling
      | {
        performance | contracts.performance,
        guidance | contracts.guidance,
        scope | contracts.text,
        support | contracts.text,
      },
    guidance = sampling.guidance,
  }
in
{
  entity-type | [| 'Quiz |] | default = 'Quiz,
  id | std.string.Matches "^QUIZ-[0-9]{2}$",
  checks-order | contracts.order checks,
  checks
    | contracts.quiz-checks id
    | { _ : Question }
    | std.contract.from_predicate (fun entries =>
      std.array.all
        (fun q => !(std.record.has_field "software-need" q && std.record.has_field "no-software" q))
        (std.record.values entries)
    ),
}
