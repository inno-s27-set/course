let contracts = import "../contracts.ncl" in
{
  entity-type | [| 'Assumption |] | default = 'Assumption,
  id
    | doc "Stable assumption reference in the form ASM:<key>."
    | contracts.assumption-id
    = "ASM:%{key}",
  key
    | doc "Filename stem shared by the Nickel source and generated page."
    | contracts.key,
  title
    | doc "Short name for the heading and index."
    | contracts.title,
  status
    | doc "Conclusion supported by the available evidence."
    | contracts.choice ["unverified", "confirmed", "refuted"],
  claim
    | doc "Uncertain premise that affects the course design."
    | contracts.text,
  basis
    | doc "Why the premise seems plausible and what remains uncertain."
    | contracts.text,
  check
    | doc "How to test the claim."
    | contracts.text,
  design-implications
    | doc "Which constraints or decisions depend on the result."
    | contracts.text,
  evidence
    | doc "Observed results, or a statement that no result is available yet."
    | contracts.text,
}
