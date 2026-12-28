let Text = std.string.Matches "\\S" in
let segment = "[a-z][a-z0-9]*(-[a-z0-9]+)*" in
let Name = std.string.Matches "^%{segment}$" in
let Source = std.string.Matches "^(%{segment}/)*%{segment}\\.ncl$" in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let prefixes = { concept = "CONCEPT", principle = "PRIN", tool = "TOOL" } in
let Kind = std.contract.from_predicate (fun k => std.record.has_field k prefixes) in
let Content = {
  title | doc "Name used in links and as the default heading." | Text,
  heading | doc "Override the heading shown on the wiki page." | optional | Text,
  introduction | doc "Text shown before the examples." | optional | Text,
  examples | doc "Inline examples in reading order." | optional | Array { body | Text, context | optional | Text },
  body | doc "Additional explanation after the examples." | optional | Text,
  continue-paragraph | doc "Append the body to the preceding paragraph when there are no examples." | optional | Bool,
  related | doc "Term IDs to link under See also." | optional | Array Text | Unique,
}
in
let TermFields =
  Content
  & {
    course-term | doc "Expose this term in the course registry." | optional | Bool,
    kind | doc "Classify the term as a concept, principle or tool." | String | Kind,
    definition | doc "Short explanation shown immediately below the heading." | Text,
    prerequisites
      | doc "Prior knowledge needed to use the term and why it matters."
      | optional
      | Array {
        item | std.contract.any_of [Text, { unresolved | Text }],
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
  members | optional | Array Text,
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
let References =
  std.contract.Sequence [
    Array Text,
    Unique,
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
    id | Text,
    concepts | optional | { _ | TermSource } | terms id,
    principles | optional | { _ | TermSource } | terms id,
    tools | optional | { _ | TermSource } | terms id,
    article | ArticleContract,
  },
  Term = TermContract,
  Section = SectionContract,
  Article = ArticleContract,
  Example = { title | Text, body | Text, topics | References, terms | References },
  Wiki = WikiContract,
  Prefixes = prefixes,
}
