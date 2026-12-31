# Keeping lab links working

Released labs may link directly to files and headings in the original public wiki.
Keep filenames, capitalization and headings stable.
Use relative links between wiki pages so the same links work in a clone.

If you move a section, leave the old file and heading in place with a short link to the new location.
Keep that route available while released labs still use it.
Search the wiki and released guides for the old path and fragment before merging.
Open an existing lab URL on GitHub and confirm it still lands at the intended heading.

For each change, follow the [indexes](README.md) to the affected pages.
Check the rendered heading links and images on GitHub and the relative paths in a fresh clone.
Include any assets in the same change.
Run examples on the stated host from the stated directory and check the failure advice too.
Use fictional host details and keep credentials, instructor notes and lab solutions out of the student wiki.

## Building the wiki

Use uv with Python 3.13 and py-nickel (the course root project pins both; Nickel evaluation no longer needs the `nickel` CLI).
For a standalone wiki checkout, prefix Python commands with `uv run --python 3.13 --with py-nickel`.
Run these commands from the wiki checkout.

```sh
uv run python build.py
uv run python build.py --check
uv run pytest test_build.py
uv run python build.py --export ../student-wiki
```

Edit student content in Nickel.
Keep CONTRIBUTING.md in Markdown.
Commit the regenerated Markdown and `registry.ncl` together.
The check compares generated files without writing them.
Export builds a fresh student directory from source.
Choose a new directory each time.
List public images and downloads explicitly in `wiki.ncl` under `assets` using paths like `assets/example.png`.

## Writing a topic article

Keep the article useful outside a particular course.
Put teaching scope, expected independence and competency mappings in the course curriculum.
Record instructor prompts, activities and checks in course plans and grading rules in assessment materials.
Membership and reading links alone say nothing about what students practised or what an instructor assessed.

List the public article path in `wiki.ncl`.
Each article generates Markdown beside its Nickel file.
Use lowercase kebab-case for directory names, file stems and local keys.
Keep related explanations together.
For example, [container storage](containers/storage.md) covers four concepts and two principles.

The [topic index](README.md#topics) lists each registered article once.
Declare the topic ID at the top level of the document.
The builder checks that it matches `TOPIC:` followed by the source path without `.ncl`.
For example, `devshell.ncl` declares `TOPIC:devshell` alongside the term `CONCEPT@TOPIC:devshell//devshell`.
The registry exposes the whole document, including `r.topics.devshell.id` and `r.topics.devshell.article.title`.
Use the full article path without `.ncl` as one registry key.
Quote keys that contain a slash.
For example, `r.topics."containers/storage".id` is `TOPIC:containers/storage`.
If you add `containers.ncl`, its ID is available as `r.topics.containers.id`.

Import the registry directly so Nickel’s Go to Definition can follow references to the original fields.
Use `../registry.ncl` from a subdirectory such as `containers` or `examples`.
Declare each term under `concepts`, `principles` or `tools` using the field name as its key.
Apply `Topic` once to the whole record.
It validates each group and derives term IDs from the kind, topic ID and field name.
List the terms in reading order in `article.sections` alongside ordinary sections.

```nickel
let r = import "registry.ncl" in
{
  id = "TOPIC:architecture",

  concepts = {
    server = {
      kind = "concept",
      title = "Server",
      definition = "A server responds to client requests.",
      related = [r.concepts.infrastructure.server],
    },
  },
  article = {
    title = "Client-server architecture",
    sections = [concepts.server],
  },
} | (import "contracts.ncl").Topic
```

Write each complete sentence on its own line in Nickel strings that contain Markdown prose.
Use a multiline string for several sentences and keep blank lines between paragraphs.

For an ordinary section, supply a title and body.
If the article itself defines a term, merge the term with the page fields as in `devshell.ncl`.
Each key must be unique within the article.
Set `course-term = true` to expose a concept, principle or tool in the flat course registry under its local key.
These keys must be unique within each selected kind.
Both registries use the same path-based ID.
Use `aliases` for other names students might search for.

For short illustrations, add an ordered `examples` array to a section.
Give each entry a Markdown `body` and an optional short `context`.
The builder adds the label and quotes every paragraph.
The definition and optional `introduction` appear before the examples.
The section’s `body` follows them.
Inline examples have no IDs.

```nickel
examples = [
  {body = m%"
    Two containers start from one image.
    Each has its own writable layer.
  "%},
  {context = "Lecture Polls", body = m%"
    Ana votes A and switches to B.
    Only B remains current.
  "%},
],
```

The contract derives each ID as `PREFIX@TOPIC:article-path//key`.
The catalog checks the prefix (`CONCEPT`, `PRIN` or `TOOL`), article path and key.
For example, the concept named `bind-mount` in `containers/storage.ncl` gets `CONCEPT@TOPIC:containers/storage//bind-mount`.
The binding `r.concepts."containers/storage".bind-mount` returns the term record.
Pass the record when a helper accepts it and select `.title` for its display name.
Pass registry records in `related`, shared `members`, resolved prerequisite items and the `topics` and `terms` of worked investigations.
For a local prerequisite, set `item = concepts.loopback-address` in the requirement.

Nickel validates each reference against the registry and keeps its metadata available.
The exported link contains the identity, title, page and, for terms, the anchor.
The two server definitions link to each other, so recursively exporting both targets would follow a cycle.
For example, a section about a web service can link to both meanings of server.

```nickel
related = [r.concepts.architecture.server, r.concepts.infrastructure.server],
```

Each topic includes the terms defined on its article and in its sections.
To share a term defined elsewhere, add an article field such as `members = [r.concepts.networking.published-port],`.
Each term counts once per topic.
Ordinary links and `related` do not add members.
The article links shared terms to their original definitions.

Use `r` for references across articles and local fields for prerequisites in the same article.
The contracts in `contracts.ncl` check the manifest, articles, sections and terms.
Run `uv run python build.py` after adding a topic or the first term of a kind in an article to refresh editor navigation.
The builder generates fresh bindings in a temporary directory and compares them with the terms that `catalog.ncl` finds in the published articles.
This catches omitted terms and mismatched names even if the checked-in registry is stale.
A misspelled field fails during Nickel evaluation.
Course authors can import the generated `registry.ncl` to use the same paths.

Changing a title preserves the ID.
Moving an article or changing a key or kind changes term IDs.
Update the affected references and keep the topic ID aligned with the article path.
The index links to the key by default.
Set `target` to link to an existing fragment such as `compare-command-lookup`.
Use `heading` to preserve a published heading when changing the index title.

## Writing a worked investigation

Use a separate page when readers need to follow evidence across topics.
List `examples/data-loss-after-redeployment.ncl` under `examples` in `wiki.ncl` to register [Data loss after redeployment](examples/data-loss-after-redeployment.md) as `r.examples.data-loss-after-redeployment`.
This field imports the example record.
The catalog assigns it the ID `EXAMPLE:data-loss-after-redeployment`.
Use one kebab-case filename directly under `examples/`.
The builder adds the page to the [worked example index](examples/README.md) and links back from each listed topic and term.
An investigation leaves topic membership unchanged.

Start with a fictional symptom and make a prediction before revealing observations.
Explain what the evidence leaves uncertain.
Change one condition and check the prediction again.
Use disposable data and a different scenario from assessed work.
Omit lab answers and instructor prompts.

Supply a title, a Markdown body, one or more topics and the specific concepts and principles used.
For example, these fields connect a storage investigation to the terms behind its checks.

```nickel
topics = [r.topics."containers/storage", r.topics.database],
terms = [
  r.concepts."containers/storage".named-volume,
  r.principles."containers/storage".replacement-reuses-mounted-data,
  r.concepts.database.composite-key,
],
```
