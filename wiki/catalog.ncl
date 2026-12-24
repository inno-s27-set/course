let C = import "contracts.ncl" in
let entries_for = fun item =>
  let topic = item.topic in
  let article = item.article in
  let sections = [article] @ article.sections in
  let terms = std.array.filter (std.record.has_field "key") sections in
  std.array.map (fun term =>
    let prefix = C.Prefixes."%{term.kind}" in
    let expected = "%{prefix}/%{topic}/%{term.key}" in
    let checked = term | std.contract.custom (fun _ t =>
      if t.id == expected then 'Ok t
      else 'Error {message = "Expected term ID %{expected}, got %{t.id}"}) in
    {
      id = checked.id,
      path = ["%{term.kind}s"] @ (std.string.split "/" topic) @ [term.key],
      page = "%{topic}.md",
      section = std.record.filter (fun name _ => name != "sections") checked,
    }
  ) terms
in
# These fields are recursive. Building the registry forces only the identity
# fields, so related links may refer back to the article being evaluated.
fun sources investigations => {
  articles = std.array.map (fun source => {
    topic = source.name,
    article = (source.load registry) | C.Article,
  }) sources,
  entries = std.array.flat_map entries_for articles,
  topics = std.array.map (fun item =>
    let name = item.topic in
    let parent = std.array.any (fun s => std.string.is_match "^%{name}/" s.name) sources in
    let local = std.array.map (fun entry => entry.id) (entries_for item) in
    let shared = if std.record.has_field "members" item.article then item.article.members else [] in
    {
      id = "TOPIC/%{name}",
      # A parent needs a field for its own ID alongside its children.
      path = ["topics"] @ (std.string.split "/" name) @ (if parent then ["_id"] else []),
      page = "%{name}.md",
      title = item.article.title,
      members = std.array.dedup (local @ shared),
    }
  ) articles,
  examples = std.array.map (fun source =>
    let name = source.name in
    let example = (source.load registry) | C.Example in
    example & {
      id = "EXAMPLE/%{name}",
      path = ["examples", name],
      page = "examples/%{name}.md",
    }
  ) investigations,
  registry = std.array.fold_left (fun acc entry =>
    let binding = if std.record.has_field "section" entry then entry.section else entry.id in
    acc & (std.array.fold_right (fun key value => {"%{key}" = value}) binding entry.path)
  ) {} (entries @ topics @ examples),
}
