# See reviews/knowledge-pilot.md for the rationale and open questions.
let r = import "../registry.ncl" in
let Expectations = import "knowledge-contract.ncl" in
let propose = fun term actions => { item = term.id, expectation = actions, proposed = true } in
[
  propose r.concepts.container-writable-layer ["apply"],
  propose r.concepts.named-volume ["recognize", "explain"],
  propose r.principles.restart-preserves-writable-layer ["apply", "explain"],
  propose r.principles.replacement-reuses-mounted-data ["explain"],

  propose r.concepts.loopback-address ["recognize"],
  propose r.concepts.published-port ["explain"],
  propose r.principles.loopback-only-publication ["apply", "explain"],

  propose r.concepts.composite-key ["apply", "explain"],
  propose r.concepts.current-state-and-event-history ["apply"],
  propose r.principles.latest-accepted-update ["apply", "explain"],
  { item = r.principles.moving-preserves-total.id, expectation = "pending" },
  propose r.concepts.test-oracle ["apply", "explain"],
] | Expectations
