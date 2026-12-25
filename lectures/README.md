# Lectures · one incident, ten weeks

Every lecture revisits the same incident so that Lab 10 is a recombination, not a new story.
Mira opens poll 17, Ana votes A, Ben votes A, and Ana switches to B.
Mira closes the poll and the class expects one vote for A and one for B.
Poll 18 stays untouched and serves as the control that rules out wider changes.

Each week asks one new question about the incident and rules out one explanation.
By Lab 10, students have already met every concept they must combine under supervision.

| Week | New question about poll 17                         | Introduced there                                                                         |
| ---- | -------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| 1    | What does the counter predict locally?             | Run a known revision; a Python dictionary keyed by voter                                 |
| 2    | Is the deployed page the merged revision?          | Prepared change; verify the deployed revision                                            |
| 3    | Does the stored vote survive replacement?          | Writable layer, named volume and mounted data                                            |
| 4    | Can a laptop reach the staging service?            | Loopback, published ports and loopback-only publication                                  |
| 5    | Is Mira signed in, and is she the owner?           | Authorization and access-rule verification                                               |
| 6    | Which value selected the wrong status branch?      | Locate code by responsibility; handler versus service rule                               |
| 7    | Which choices are current, and in which poll?      | Composite key, current state versus history, grouping                                    |
| 8    | Would a green check notice a wrong split?          | Test oracle, measurement boundary and CI interpretation                                  |
| 9    | Which events belong to this one request?           | Request correlation and reconciling a metric with its records                            |
| 10   | Which candidate repair is correct, on which input? | Reproduce, diagnose, evaluate repairs and checks, judge compliance, communicate evidence |

## Slide tracking

Every `session.ncl` exports an ordered `slides` list. Each entry names a slide (`id`) and the items taught on it (`teaching`: registry item ID to role, such as `introduce` or `guided`), using the `slide` contract in [`design/contracts.ncl`](../design/contracts.ncl).
For a lecture with an `introduce` list, the union of slide teaching equals that list.
Lecture 7 has no session list, so its slides are derived from the per-slide `coverage.teaching` in its `lecture.ncl` and union to its activities' teaching.
Lectures without a deck yet name their planned slides from the focus beats (Lecture 3: one per activity).
Rename them when the deck is authored, keeping the teaching links.
`design/helpers/plans.py` rejects duplicate slide IDs and slide teaching that disagrees with the roll-up.

Lectures 3, 4 and 7 already have detailed sessions or slides.
Lectures 1, 2, 5, 6, 8, 9 and 10 are prototypes in the structured style of Lecture 4: a problem, a 90-minute focus arc and registry `introduce` and tool links in each `session.ncl`.
They are not yet detailed activity schedules, because their weekly plans and labs are still drafts without outcomes and checks.
