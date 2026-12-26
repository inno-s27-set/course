{
  id = "CDR:private_lectures_repository",
  key = "private_lectures_repository",
  title = "Keep lectures in one private repository and release them steadily",
  status = "Accepted",
  introduction = "Accepted on 25 December 2026.",
  sections = [
    {
      heading = "Decision",
      text = m%"
        Pin one private repository, [`inno-s27-set/lectures`](https://github.com/inno-s27-set/lectures), as the `lectures/` course submodule.
        Set `update = none`, as for the private labs in [CDR:private_labs_repository](private_labs_repository.md).
        Assume every instructor has access to it.
        Instructors initialize the pinned checkout before validating weekly plans or building a deck:

        ```sh
        git submodule update --init --checkout -- lectures
        ```

        Keep each lecture in its own `lecture-NN/` directory in that repository.
        The `session.ncl` files keep importing the course registry and contracts at `../../design/`, so weekly plans keep importing `lectures/lecture-NN/session.ncl` unchanged.
        Their history arrived by subtree split from this repository, at the same tree as the last public `lectures/` revision.
        Do not rewrite public course history to remove it.
        Earlier public commits remain reachable, so moving the directory does not unpublish those prototypes.
        It stops future lectures, decks and instructor notes from accumulating in the public repository.

        Release lectures steadily, one per week.
        Keep a lecture private until its week is taught.
        Then publish only its student PDF, built without instructor notes, as a GitHub release on this public repository.
        Name the release `lecture-NN/v1`, attach the file as `lecture-NN.pdf` and record the exact lectures commit and the course commit that pins it in the release notes.
        Publish corrections as `lecture-NN/v2` and so on.
        The full procedure lives in the lectures repository README.
      "%,
    },
    {
      heading = "Alternatives and costs",
      text = m%"
        Keeping lectures in the public course repository is simpler for students to browse.
        It also exposes future weeks, planned answers and instructor notes before their week.
        Removing `lectures/` without a submodule would break every weekly plan import and the helpers that read `session.ncl`.
        Vendoring copies of the session records in the course would drift from the decks they describe.
        One private repository, pinned at one revision, lets instructors review a lecture change and the course pin that adopts it in two commits.
      "%,
    },
    {
      heading = "Consequences",
      text = m%"
        Instructors with repository access can read every lecture.
        Students can clone the course without credentials and without the private checkout.
        Students receive each lecture only through its steady release, so a lecture without a deck yet has nothing to release.
        Weekly plan validation and report generation require both pinned private checkouts, labs and lectures.
        Course tooling that traverses the checkout stops at the submodule, as it already does for labs.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Reconsider a separate published repository per lecture if release assets on this repository prove hard for students to find or cite.
        Reconsider access or layout if an instructor needs one week without access to later weeks, or if a release rehearsal cannot reproduce an earlier lecture while later weeks advance.
      "%,
    },
  ],
} | (import "../decision.ncl")
