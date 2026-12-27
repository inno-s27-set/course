# Hypothetical decisions for the storage example in design/model.md.
let r = import "../../registry.ncl" in
let Expectations = import "../../curriculum/knowledge-contract.ncl" in
[
  { item = r.concepts.named-volume.id, expectation = ["recognize", "explain"] },
  { item = r.principles.replacement-reuses-mounted-data.id, expectation = ["explain"] },
  { item = r.concepts.bind-mount.id, expectation = "excluded" },
  { item = r.principles.restart-preserves-writable-layer.id, expectation = "pending" },
] | Expectations
