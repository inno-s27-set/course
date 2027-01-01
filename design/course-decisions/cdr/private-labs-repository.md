<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/private-labs-repository.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:private-labs-repository · Keep all lab sources in one private repository

Accepted on 23 December 2026.
Supersedes [CDR:independent-lab-histories](independent-lab-histories.md).

## Why one repository?

The previous trial gave each lab its own private history, permissions and course pin.
A correction spanning several labs required coordinating several commits and updating several pins.
Pin one private repository as the `labs/` course submodule, with one [self-contained directory per lab](keep-labs-self-contained.md) on the same branch.
Instructors can review and commit changes to all affected labs together.

## Consequences

Instructors need the [pinned checkout](../../labs/lifecycle.md#instructor-checkout) to author and validate weekly plans and generate weekly reports.
They can read all ten labs.
Students can read the generated materials and use [published labs](use-practice-forks.md) without private access.

## Revisit when

Record the exact private commit and directory for each release.
Reconsider separate repositories if instructors need access restricted by week or if a [release rehearsal](../../labs/lifecycle.md#release-rehearsals) cannot reproduce an earlier lab while later weeks advance.
