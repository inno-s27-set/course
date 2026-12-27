let c = import "../contracts.ncl" in
let r = import "../registry.ncl" in
let ids = fun terms => std.array.map (fun term => term.id) (std.record.values terms) in
let Item = c.choice (ids r.concepts @ ids r.principles) in
let Performance = c.choice ["recognize", "recall", "explain", "apply"] in
let Actions = std.contract.Sequence [Array Performance, std.array.NonEmpty, c.unique] in
let Decision = std.contract.any_of [c.choice ["pending", "excluded"], Actions] in
let OnePerItem = std.contract.from_predicate (fun entries =>
  let items = std.array.map (fun entry => entry.item) entries in
  items == std.array.dedup items
) in
std.contract.Sequence [Array { item | Item, expectation | Decision }, OnePerItem]
