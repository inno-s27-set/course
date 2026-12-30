<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/prepare-change.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:prepare-change · Prepare a focused change for review

## Description

Given a small supplied change and unrelated local edits, the student can prepare and verify the intended set of changes for review and trace the reviewed change into its target branch.

## Why it matters

A focused diff lets a teammate review the intended fix without accidentally publishing local configuration.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Compare local changes with the requested scope (`compare-scope`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a marked task description to explain how the working tree and staged changes differ.
  **Evidence.**
  A list of intended and unrelated edits with their staging status.
  **Tools.** None
- **Intermediate.**
  For a changed patch, inspect both diffs and justify which edits belong to the task.
  **Evidence.**
  A scope classification of staged and unstaged edits tied to the request.
  **Tools.** None
- **Advanced.**
  When earlier staged work overlaps the patch, compare both versions and explain where ownership is unclear.
  **Evidence.**
  Overlapping edits traced to their versions and any unresolved scope decisions.
  **Tools.** None

### Stage only the intended edits (`stage-edits`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Stage the specified files in Git and explain which local work stays outside the staged change.
  **Evidence.**
  Staged files and an intact unrelated edit in the working tree.
  **Tools.** `TOOL@TOPIC:integration//git`
- **Intermediate.**
  For a mixed file, use Git to stage the intended hunks and explain how staging preserves unrelated work.
  **Evidence.**
  Selected hunks and the remaining local diff showing preserved edits.
  **Tools.** `TOOL@TOPIC:integration//git`
- **Advanced.**
  When changes share a hunk, refine the Git index entry and explain what cannot safely be separated.
  **Evidence.**
  A partial staged diff, preserved local work and any inseparable lines flagged for review.
  **Tools.** `TOOL@TOPIC:integration//git`

### Justify the final staged change (`review-diff`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a supplied checklist to explain one inclusion and one exclusion in the final diff.
  **Evidence.**
  A staged edit and a preserved exclusion matched to the checklist.
  **Tools.** None
- **Intermediate.**
  For a different change, inspect the staged diff and justify every inclusion and exclusion against scope.
  **Evidence.**
  An annotated staged diff and an account of excluded edits.
  **Tools.** None
- **Advanced.**
  When a required edit depends on an excluded change, review the staged version in isolation and explain any remaining dependency.
  **Evidence.**
  A dependency traced across the two diffs and a reasoned readiness decision.
  **Tools.** None

### Trace an approved change to its merge (`trace-approval`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a supplied checklist to match a pull request to its target, approved head and resulting merge.
  **Evidence.**
  Target repository and branch, reviewer, approved revision and merge ID.
  **Tools.** None
- **Intermediate.**
  For a changed pull request, determine whether the approval covers the final edits under the stated review rule.
  **Evidence.**
  Revision comparison, applicable rule and justified decision to merge or seek another review.
  **Tools.** None
- **Advanced.**
  Reconstruct which approved edits reached the target after several overlapping merges and identify remaining uncertainty.
  **Evidence.**
  Review history and target diffs with any unmatched edits and limits on attribution.
  **Tools.** None

### Apply or reverse a patch within the intended scope while preserving other work (`apply-and-reverse-patch`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use git apply to apply and reverse the supplied patch and explain the changes.
  **Evidence.**
  Show both checks and the two diffs at start, after application and after reversal, including empty results.
  **Tools.** `TOOL@TOPIC:integration//git`
- **Intermediate.**
  Choose and justify the git apply direction and target layers for a changed request among unrelated edits.
  **Evidence.**
  Annotate the before and after diffs to justify the exact hunks changed and preserved.
  **Tools.** `TOOL@TOPIC:integration//git`
- **Advanced.**
  When edits overlap, check the patch with git apply and decide which changes can safely proceed.
  **Evidence.**
  Show the conflicting context, a safe stop or verified partial result, both final diffs and which requested changes remain outstanding.
  **Tools.** `TOOL@TOPIC:integration//git`

### Check a patch against its parent change in Git (`check-reversal`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Compare the named commit with its parent in Git and check the supplied patch in reverse without applying it.
  **Evidence.**
  Show the affected hunk and the result of git apply --reverse --check.
  **Tools.** `TOOL@TOPIC:integration//git`
- **Intermediate.**
  Select the parent and path for a changed regression and check whether the reverse patch applies in Git.
  **Evidence.**
  Show the selected comparison, relevant edits and reverse check result.
  **Tools.** `TOOL@TOPIC:integration//git`
- **Advanced.**
  When a reverse check succeeds on a diverged branch, use Git to determine whether reversal would remove unrelated work.
  **Evidence.**
  Compare the parent change, patch context and current diff and justify proceeding or stopping.
  **Tools.** `TOOL@TOPIC:integration//git`

### Review a protected pull request on GitHub (`review-pull-request`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Check the supplied GitHub pull request target, observe the blocked merge and review the specified head with a partner.
  **Evidence.**
  Show the target, blocking rule, reviewer and approved head on GitHub.
  **Tools.** `TOOL@TOPIC:integration//github`
- **Intermediate.**
  After a new push, check whether the GitHub review still covers the proposed head and request another review if needed.
  **Evidence.**
  Show the changed head, review history and current merge status.
  **Tools.** `TOOL@TOPIC:integration//github`
- **Advanced.**
  Resolve conflicting reviews on a GitHub pull request after the target branch moves.
  **Evidence.**
  Show which reviews apply to the current comparison and justify the merge decision from the protection rules.
  **Tools.** `TOOL@TOPIC:integration//github`
