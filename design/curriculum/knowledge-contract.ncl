let c = import "../contracts.ncl" in
let Decision = std.contract.any_of [c.choice ["pending", "excluded"], c.knowledge-actions] in
let OnePerItem =
  std.contract.from_predicate (fun entries =>
    let items = std.array.map (fun entry => entry.item.id) entries in
    items == std.array.dedup items
  )
in
std.contract.Sequence [ Array { item | c.term, expectation | Decision, proposed | optional | Bool }, OnePerItem]
