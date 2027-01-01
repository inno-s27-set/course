{
  key = "release-lecture-pdfs",
  title = "Publish each student PDF after its lecture",
  status = "Accepted",
  introduction = m%"
    Accepted on 25 December 2026.
    Release one lecture per week after teaching it.
    Publish only the student PDF without instructor notes as a GitHub release on the public course repository.
  "%,
  sections = [
    {
      heading = "Timing and access",
      text = m%"
        Publishing all decks in advance would let students prepare from the slides but would reveal planned answers before the tutorial.
        Releasing each deck after class keeps those answers available for revision.
        Students depend on staff publishing every week, and a lecture without a deck has no PDF to release.
      "%,
    },
    {
      heading = "Corrections and review",
      text = m%"
        Follow the [release procedure](../../../lectures/README.md#release-steadily-one-lecture-per-week).
        Attach `lecture-NN.pdf` to `lecture-NN/v1` and record the [lectures commit](private-lectures-repository.md) and the course commit that pins it.
        Publish corrections as `lecture-NN/v2` and so on so earlier versions remain citable.
        Reconsider a published repository per lecture if students struggle to find or cite the release assets.
      "%,
    },
  ],
} | (import "../decision.ncl")
