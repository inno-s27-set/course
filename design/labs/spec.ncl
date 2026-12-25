let Draft = import "draft.ncl" in
let Exercise = import "exercise.ncl" in
std.contract.custom (fun label value =>
  let contract = if std.record.has_field "draft" value then Draft else Exercise in
  std.contract.check contract label value
)
