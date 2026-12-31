let Text = std.string.Matches "\\S" in
let segment = "[a-z][a-z0-9]*(-[a-z0-9]+)*" in
let Name = std.string.Matches "^%{segment}$" in
let Source = std.string.Matches "^(%{segment}/)*%{segment}\\.ncl$" in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let prefixes = { concept = "CONCEPT", principle = "PRIN", tool = "TOOL" } in
let termTypes = { concept = 'Concept, principle = 'Principle, tool = 'Tool } in
let Kind = std.contract.from_predicate (fun k => std.record.has_field k prefixes) in
# Resolve against the registry generated from this manifest. Preserve the canonical
# fields for Nickel, but serialize only the link so reciprocal terms remain finite.
let registry = import "registry.ncl" in
let link = fun target fields =>
  std.array.fold_left
    (fun acc key =>
      if std.record.has_field key fields then
        acc
      else
        acc & { "%{key}" | not_exported = target."%{key}" }
    )
    fields
    (std.record.fields target)
in
let TopicRef =
  std.contract.custom (fun _ ref =>
    if !(std.is_record ref && std.record.has_field "article" ref && std.string.is_match "^TOPIC:" ref.id) then
      'Error { message = "Expected a wiki topic" }
    else
      let name = std.string.replace "TOPIC:" "" ref.id in
      let topic = registry.topics."%{name}" in
      if topic.id == ref.id then
        'Ok (link topic { id = topic.id, title = topic.article.title, page = "%{name}.md" })
      else
        'Error { message = "Unknown wiki topic" }
  )
in
let TermRef =
  std.contract.custom (fun _ ref =>
    if !(std.is_record ref && std.record.has_field "kind" ref && std.record.has_field ref.kind prefixes) then
      'Error { message = "Expected a wiki term" }
    else
      let prefix = prefixes."%{ref.kind}" in
      let name = std.array.at 0 (std.string.split "//" (std.string.replace "%{prefix}@TOPIC:" "" ref.id)) in
      let term = registry."%{ref.kind}s"."%{name}"."%{ref.key}" in
      if term.id == ref.id && term.kind == ref.kind then
        'Ok (
          link
            term
            {
              id = term.id,
              title = term.title,
              page = "%{name}.md",
              target = std.record.get_or "target" term.key term,
            }
        )
      else
        'Error { message = "Unknown wiki term" }
  )
in
let UniqueRefs =
  std.contract.from_predicate (fun refs =>
    let ids = std.array.map (fun ref => ref.id) refs in
    ids == std.array.dedup ids
  )
in
let ExampleTerm =
  std.contract.Sequence [
    TermRef,
    std.contract.from_predicate (fun term => term.kind == "concept" || term.kind == "principle"),
  ]
in
let Content = {
  title | doc "Name used in links and as the default heading." | Text,
  heading | doc "Override the heading shown on the wiki page." | optional | Text,
  introduction | doc "Text shown before the examples." | optional | Text,
  examples | doc "Inline examples in reading order." | optional | Array { body | Text, context | optional | Text },
  body | doc "Additional explanation after the examples." | optional | Text,
  continue-paragraph | doc "Append the body to the preceding paragraph when there are no examples." | optional | Bool,
  related | doc "Terms to link under See also." | optional | Array TermRef | UniqueRefs,
}
in
let TermFields =
  Content
  & {
    entity-type
      | std.contract.from_predicate (fun tag => tag == termTypes."%{kind}")
      | default
      = termTypes."%{kind}",
    course-term | doc "Expose this term in the course registry." | optional | Bool,
    kind | doc "Classify the term as a concept, principle or tool." | String | Kind,
    definition | doc "Short explanation shown immediately below the heading." | Text,
    prerequisites
      | doc "Prior knowledge needed to use the term and why it matters."
      | optional
      | Array {
        item | std.contract.any_of [{ unresolved | Text }, TermRef],
        performance | Text,
        reason | Text,
        source | Text,
      }
      | std.array.NonEmpty,
    aliases | doc "Other names for this term." | optional | Array Text | Unique,
    question | doc "Question this term helps the reader answer." | optional | Text,
    target | doc "Link to this page anchor instead of the term key." | optional | Text,
  }
in
let TermContract = TermFields & { id | Text, key | Name } in
let SectionContract = std.contract.any_of [Content, TermContract] in
let Page = {
  members | optional | Array TermRef,
  sections | Array SectionContract,
  footer | optional | Bool,
}
in
let UniqueKeys =
  std.contract.from_predicate (fun article =>
    let sections = [article] @ article.sections in
    let terms = std.array.filter (std.record.has_field "key") sections in
    let keys = std.array.map (fun t => t.key) terms in
    keys == std.array.dedup keys
  )
in
let ArticleContract =
  std.contract.Sequence [
    std.contract.any_of [Content & Page, TermContract & Page],
    UniqueKeys,
  ]
in
let References = fun reference =>
  std.contract.Sequence [
    Array reference,
    UniqueRefs,
    std.contract.from_predicate (fun refs => std.array.length refs > 0),
  ]
in
let WikiContract = {
  index
    | {
      title | Text,
      introduction | Text,
      groups | { concept | Text, principle | Text, tool | Text },
      symptoms | Text,
      problems | Array { label | Text, target | Text, detail | Text },
      footer | Text,
    },
  articles
    | Array Source
    | Unique
    | std.contract.from_predicate (std.array.all (fun s => !(std.string.is_match "^examples/" s))),
  examples | Array (std.string.Matches "^examples/%{segment}\\.ncl$") | Unique,
  related | Text,
  footer | Text,
  assets | Array Text | Unique,
}
in
# Terms that double as articles can also carry page fields.
# ArticleContract checks the complete record after key and ID generation.
let TermSource = TermFields & { .. } in
let terms = fun topic =>
  std.contract.custom (fun _ entries =>
    'Ok (
      std.record.map
        (fun name term =>
          let prefix = prefixes."%{term.kind}" in
          term & { key = name, id = "%{prefix}@%{topic}//%{name}" }
        )
        entries
    )
  )
in
{
  Topic = {
    entity-type | [| 'Topic |] | default = 'Topic,
    id | Text,
    concepts | optional | { _ | TermSource } | terms id,
    principles | optional | { _ | TermSource } | terms id,
    tools | optional | { _ | TermSource } | terms id,
    article | ArticleContract,
  },
  Term = TermContract,
  Section = SectionContract,
  Article = ArticleContract,
  TopicReference = TopicRef,
  Link = link,
  Example = {
    entity-type | [| 'Example |] | default = 'Example,
    title | Text,
    body | Text,
    topics | References TopicRef,
    terms | References ExampleTerm,
  },
  Wiki = WikiContract,
  Prefixes = prefixes,
}
