let C = import "contracts.ncl" in
let entries_for = fun item =>
  let topic = item.topic in
  let article = item.article in
  let sections = [article] @ article.sections in
  let terms = std.array.filter (std.record.has_field "key") sections in
  std.array.map
    (fun term =>
      let prefix = C.Prefixes."%{term.kind}" in
      let expected = "%{prefix}@TOPIC:%{topic}//%{term.key}" in
      let checked =
        term
          | std.contract.custom (fun _ t =>
            if t.id == expected then
              'Ok t
            else
              'Error { message = "Expected term ID %{expected}, got %{t.id}" }
          )
      in
      {
        id = checked.id,
        path = ["%{term.kind}s", topic, term.key],
        page = "%{topic}.md",
        section = std.record.filter (fun name _ => name != "sections") checked,
      }
    )
    terms
in
# Derive the expected registry independently from the published sections.
fun sources investigations =>
  {
    articles =
      std.array.map
        (fun source =>
          {
            topic = source.name,
            id =
              source.load.id
                | std.contract.custom (fun _ id =>
                  if id == "TOPIC:%{source.name}" then
                    'Ok id
                  else
                    'Error { message = "Expected topic ID TOPIC:%{source.name}" }
                ),
            article = source.load.article | C.Article,
          }
        )
        sources,
    entries = std.array.flat_map entries_for articles,
    topics =
      std.array.map
        (fun item =>
          let name = item.topic in
          let local = std.array.map (fun entry => entry.id) (entries_for item) in
          let shared = if std.record.has_field "members" item.article then item.article.members else [] in
          {
            id = item.id,
            path = ["topics", name],
            page = "%{name}.md",
            title = item.article.title,
            members = std.array.dedup (local @ shared),
          }
        )
        articles,
    examples =
      std.array.map
        (fun source =>
          let name = source.name in
          let example = source.load | C.Example in
          example
          & {
            id = "EXAMPLE:%{name}",
            path = ["examples", name],
            page = "examples/%{name}.md",
          }
        )
        investigations,
    registry =
      std.array.fold_left
        (fun acc entry =>
          acc & (std.array.fold_right (fun key value => { "%{key}" = value }) entry.value entry.path)
        )
        {}
        (
          std.array.map (fun e => { path = e.path, value = e.section }) entries
          @ std.array.map (fun s => { path = ["topics", s.name], value = s.load }) sources
          @ std.array.map (fun s => { path = ["examples", s.name], value = s.load }) investigations
        ),
  }
