{
  key = "prepare-change",
  title = "Prepare a focused change for review",
  status = "proposed",
  description = "Given a small supplied change and unrelated local edits, the student can prepare and verify the intended set of changes for review and trace the reviewed change into its target branch.",
  rationale = "A focused diff lets a teammate review the intended fix without accidentally publishing local configuration.",
  indicators-order = ["compare-scope", "stage-edits", "review-diff", "trace-approval", "apply-and-reverse-patch"],
  indicators = {
    compare-scope = {
      action = "Compare local changes with the requested scope",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Use a marked task description to explain how the working tree and staged changes differ.",
          evidence = "A list of intended and unrelated edits with their staging status.",
        },
        intermediate = {
          performance = "For a changed patch, inspect both diffs and justify which edits belong to the task.",
          evidence = "A scope classification of staged and unstaged edits tied to the request.",
        },
        advanced = {
          performance = "When earlier staged work overlaps the patch, compare both versions and explain where ownership is unclear.",
          evidence = "Overlapping edits traced to their versions and any unresolved scope decisions.",
        },
      },
    },
    stage-edits = {
      action = "Stage only the intended edits",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Follow the supplied file selection and explain which local work stays outside the staged change.",
          evidence = "Staged files and an intact unrelated edit in the working tree.",
        },
        intermediate = {
          performance = "For a mixed file, choose the intended hunks and explain how staging preserves unrelated work.",
          evidence = "Selected hunks and the remaining local diff showing preserved edits.",
        },
        advanced = {
          performance = "When changes share a hunk, refine the selection and explain what cannot safely be separated.",
          evidence = "A partial staged diff, preserved local work and any inseparable lines flagged for review.",
        },
      },
    },
    review-diff = {
      action = "Justify the final staged change",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Use a supplied checklist to explain one inclusion and one exclusion in the final diff.",
          evidence = "A staged edit and a preserved exclusion matched to the checklist.",
        },
        intermediate = {
          performance = "For a different change, inspect the staged diff and justify every inclusion and exclusion against scope.",
          evidence = "An annotated staged diff and an account of excluded edits.",
        },
        advanced = {
          performance = "When a required edit depends on an excluded change, review the staged version in isolation and explain any remaining dependency.",
          evidence = "A dependency traced across the two diffs and a reasoned readiness decision.",
        },
      },
    },
    trace-approval = {
      action = "Trace an approved change to its merge",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Use a supplied checklist to match a pull request to its target, approved head and resulting merge.",
          evidence = "Target repository and branch, reviewer, approved revision and merge ID.",
        },
        intermediate = {
          performance = "For a changed pull request, determine whether the approval covers the final edits under the stated review rule.",
          evidence = "Revision comparison, applicable rule and justified decision to merge or seek another review.",
        },
        advanced = {
          performance = "Reconstruct which approved edits reached the target after several overlapping merges and identify remaining uncertainty.",
          evidence = "Review history and target diffs with any unmatched edits and limits on attribution.",
        },
      },
    },
    apply-and-reverse-patch = {
      action = "Apply or reverse a patch within the intended scope while preserving other work",
      intrinsic = "TOOL@TOPIC:integration//git",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Follow a supplied round trip and explain the changes.",
          evidence = "Show both checks and the two diffs at start, after application and after reversal, including empty results.",
        },
        intermediate = {
          performance = "Choose direction and layers for a changed request among unrelated edits.",
          evidence = "Annotate the before and after diffs to justify the exact hunks changed and preserved.",
        },
        advanced = {
          performance = "Handle overlapping edits.",
          evidence = "Show the conflicting context, a safe stop or verified partial result, both final diffs and which requested changes remain outstanding.",
        },
      },
    },
  },
} | (import "../competency.ncl")
