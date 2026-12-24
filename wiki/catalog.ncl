let C = import "contracts.ncl" in
let entries_for = fun item =>
  let topic = item.topic in
  let article = item.article in
  let sections = [article] @ article.sections in
  let terms = std.array.filter (std.record.has_field "key") sections in
  std.array.map (fun term =>
    let prefix = C.Prefixes."%{term.kind}" in
    {
      id = "%{prefix}/%{topic}/%{term.key}",
      path = ["%{term.kind}s"] @ (std.string.split "/" topic) @ [term.key],
      page = "%{topic}.md",
      section = std.record.filter (fun name _ => name != "sections") term,
    }
  ) terms
in
# These fields are recursive. Building the registry forces only the identity
# fields, so related links may refer back to the article being evaluated.
fun sources => {
  articles = std.array.map (fun source => {
    topic = source.topic,
    article = (source.load registry) | C.Article,
  }) sources,
  entries = std.array.flat_map entries_for articles,
  registry = std.array.fold_left (fun acc entry =>
    acc & (std.array.fold_right (fun key value => {"%{key}" = value}) entry.id entry.path)
  ) {} entries,
}
