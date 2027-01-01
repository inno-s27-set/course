{
  key = "private-lectures-repository",
  title = "Keep lecture sources in one private repository",
  status = "Accepted",
  introduction = m%"
    Accepted on 25 December 2026.
    Pin [the lectures repository](https://github.com/inno-s27-set/lectures) as the `lectures/` course submodule with `update = none`.
  "%,
  sections = [
    {
      heading = "Why keep the source private?",
      text = m%"
        Keeping lectures in the public course would be simpler to browse but would expose future weeks, planned answers and instructor notes.
        The subtree split preserved the last public tree and its history.
        Leave the public history intact.
        Earlier prototypes remain reachable, while the [student releases](release-lecture-pdfs.md) control access to new material.
      "%,
    },
    {
      heading = "Why a submodule?",
      text = m%"
        Removing the directory would break weekly plan imports.
        Copying session records into the course could let them drift from their decks.
        Keeping each `lectures/lecture-NN/session.ncl` at its existing path preserves imports in both directions, including the registry and contracts under `../../design/`.
        Instructors review a lecture change and the course pin that adopts it in two commits.

        Students can clone the course without credentials.
        Instructors need the [pinned lectures checkout](../../../lectures/README.md#instructor-checkout) to build decks and both private [lab](private-labs-repository.md) and lecture checkouts to validate plans and generate weekly reports.
        Course tools that walk the public tree stop at the submodule.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        This layout assumes all instructors can read all weeks.
        Reconsider it if an instructor needs access to only one week or a rehearsal cannot reproduce an earlier lecture after later weeks change.
      "%,
    },
  ],
} | (import "../decision.ncl")
