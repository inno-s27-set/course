# Hypothetical decisions for the storage example in design/model.md.
let r = import "../../registry.ncl" in
let Expectations = import "../../curriculum/knowledge-contract.ncl" in
[
  { item = r.concepts.named-volume, expectation = ["recognize", "explain"] },
  { item = r.principles.replacement-reuses-mounted-data, expectation = ["explain"] },
  { item = r.concepts.bind-mount, expectation = "excluded" },
  { item = r.principles.restart-preserves-writable-layer, expectation = "pending" },
] | Expectations
