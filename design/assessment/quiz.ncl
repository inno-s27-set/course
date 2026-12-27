let contracts = import "../contracts.ncl" in
let Question =
  contracts.quiz-question
  & {
    id | std.string.Matches "^CHECK@QUIZ-[0-9]{2}//[a-z][a-z0-9-]*$",
    kind = 'Quiz,
    week | std.number.PosNat,
    competency | std.string.Matches "^CMP:[a-z][a-z0-9-]*$",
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
  id | std.string.Matches "^QUIZ-[0-9]{2}$",
  check-order | not_exported | Array contracts.key,
  check-by-id | not_exported | contracts.key-fields,
  checks
    | Array Question
    | std.contract.from_predicate (
      std.array.all (fun q =>
        !(std.record.has_field "software-need" q && std.record.has_field "no-software" q)
      )
    )
    =
      let scope = id in
      contracts.ordered
        check-order
        (
          std.record.map
            (fun key body =>
              body
              & {
                id = "CHECK@%{scope}//%{key}",
                operation-scope = "%{scope}//CHECK:%{key}",
              }
            )
            check-by-id
        ),
}
