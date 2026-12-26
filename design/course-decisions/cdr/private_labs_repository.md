<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/private_labs_repository.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:private_labs_repository · Keep self-contained labs in one private repository

Accepted on 23 December 2026.
Supersedes [CDR:independent_lab_histories](independent_lab_histories.md).

## Decision

Pin one private repository as the `labs/` course submodule.
Instructors need the [pinned checkout](../../labs/lifecycle.md#instructor-checkout) to author and validate weekly plans and generate weekly reports.
Students can read the generated materials and use published labs without private access.
Keep each lab in a separate `lab-NN/` directory on the same branch.
Each directory owns all its application code, requirements, instructions, configuration, dependencies, fixtures, checks and patches.
Even identical files are independent copies.
No lab imports files from another lab, a shared directory or a common application baseline.

Course tooling may validate and export any lab using that directory alone as the source of student files.
[Publish each lab separately](../../labs/lifecycle.md#prepare-and-publish-a-lab) with its own Git history.
Students can fork any week without completing an earlier lab.

## Why this layout

The previous trial gave each lab its own private history, permissions and course pin.
A correction spanning several labs required coordinating several commits and updating several pins.
One repository lets instructors review and commit all affected copies together.
Publication already creates an independent starting point for each week.

Students start from the README in their fork.
Keeping [student guidance with each lab](../../labs/README.md#ownership) lets instructors tailor setup and troubleshooting to that week’s software and level of support.
A later edit to shared instructions could otherwise leave an earlier fork with commands for a different version.
Instructors can compare copies and [apply corrections selectively](../../labs/lifecycle.md#selective-corrections).

## Consequences

Instructors with repository access can read every lab.
The course pins one snapshot of all ten directories.
Record the exact private commit and directory for each release so earlier labs can still be reproduced and corrected independently.
A correction applies only to the copies instructors explicitly edit and test.
Copies can drift, and deliberate differences must survive such edits.

## Revisit when

Reconsider separate repositories if instructors need access restricted by week or if a release rehearsal cannot reproduce an earlier lab while later weeks advance.
