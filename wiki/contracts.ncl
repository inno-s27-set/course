let Text = std.string.Matches "\\S" in
let segment = "[a-z][a-z0-9]*(-[a-z0-9]+)*" in
let Name = std.string.Matches "^%{segment}$" in
let Source = std.string.Matches "^(%{segment}/)*%{segment}\\.ncl$" in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let prefixes = { concept = "CONCEPT", principle = "PRIN", tool = "TOOL" } in
let Kind = std.contract.from_predicate (fun k => std.record.has_field k prefixes) in
let Content = {
  title | Text,
  heading | optional | Text,
  introduction | optional | Text,
  examples | optional | Array { body | Text, context | optional | Text },
  body | optional | Text,
  continue-paragraph | optional | Bool,
  related | optional | Array Text | Unique,
}
in
let TermContract =
  Content
  & {
    id | Text,
    key | Name,
    course-term | optional | Bool,
    kind | String | Kind,
    definition | Text,
    prerequisites
      | optional
      | Array {
        item | std.contract.any_of [Text, { unresolved | Text }],
        performance | Text,
        reason | Text,
        source | Text,
      }
      | std.array.NonEmpty,
    aliases | optional | Array Text | Unique,
    question | optional | Text,
    target | optional | Text,
  }
in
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
{
  Term = TermContract,
  Section = SectionContract,
  Article = ArticleContract,
  Example = { title | Text, body | Text, topics | References, terms | References },
  Wiki = WikiContract,
  Prefixes = prefixes,
  terms = fun topic =>
    std.contract.custom (fun _ entries =>
      'Ok (
        std.record.map
          (fun name term =>
            let prefix = prefixes."%{term.kind}" in
            term & { key = name, id = "%{prefix}@%{topic}//%{name}" }
          )
          entries
      )
    ),
}
