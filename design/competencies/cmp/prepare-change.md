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
- **Intermediate.**
  For a changed patch, inspect both diffs and justify which edits belong to the task.
  **Evidence.**
  A scope classification of staged and unstaged edits tied to the request.
- **Advanced.**
  When earlier staged work overlaps the patch, compare both versions and explain where ownership is unclear.
  **Evidence.**
  Overlapping edits traced to their versions and any unresolved scope decisions.

### Stage only the intended edits (`stage-edits`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the supplied file selection and explain which local work stays outside the staged change.
  **Evidence.**
  Staged files and an intact unrelated edit in the working tree.
- **Intermediate.**
  For a mixed file, choose the intended hunks and explain how staging preserves unrelated work.
  **Evidence.**
  Selected hunks and the remaining local diff showing preserved edits.
- **Advanced.**
  When changes share a hunk, refine the selection and explain what cannot safely be separated.
  **Evidence.**
  A partial staged diff, preserved local work and any inseparable lines flagged for review.

### Justify the final staged change (`review-diff`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a supplied checklist to explain one inclusion and one exclusion in the final diff.
  **Evidence.**
  A staged edit and a preserved exclusion matched to the checklist.
- **Intermediate.**
  For a different change, inspect the staged diff and justify every inclusion and exclusion against scope.
  **Evidence.**
  An annotated staged diff and an account of excluded edits.
- **Advanced.**
  When a required edit depends on an excluded change, review the staged version in isolation and explain any remaining dependency.
  **Evidence.**
  A dependency traced across the two diffs and a reasoned readiness decision.

### Trace an approved change to its merge (`trace-approval`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a supplied checklist to match a pull request to its target, approved head and resulting merge.
  **Evidence.**
  Target repository and branch, reviewer, approved revision and merge ID.
- **Intermediate.**
  For a changed pull request, determine whether the approval covers the final edits under the stated review rule.
  **Evidence.**
  Revision comparison, applicable rule and justified decision to merge or seek another review.
- **Advanced.**
  Reconstruct which approved edits reached the target after several overlapping merges and identify remaining uncertainty.
  **Evidence.**
  Review history and target diffs with any unmatched edits and limits on attribution.

### Apply or reverse a patch within the intended scope while preserving other work (`apply-and-reverse-patch`)

**Intrinsic interface** TOOL@TOPIC:integration//git

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow a supplied round trip and explain the changes.
  **Evidence.**
  Show both checks and the two diffs at start, after application and after reversal, including empty results.
- **Intermediate.**
  Choose direction and layers for a changed request among unrelated edits.
  **Evidence.**
  Annotate the before and after diffs to justify the exact hunks changed and preserved.
- **Advanced.**
  Handle overlapping edits.
  **Evidence.**
  Show the conflicting context, a safe stop or verified partial result, both final diffs and which requested changes remain outstanding.
