---
id: doc-2
title: Course wiki implementation plan
created_date: '2026-12-21T15:20:19Z'
---
## 1. Publish the shared reference

Create or reuse the public Git repository `inno-s27-set/wiki`. Start with Markdown rendered on GitHub so setup help works before Nix or any local service starts. Review the SE Toolkit devShell and SSH examples referenced in `design/delivery/reference.md` and the course topic guides. Write student-facing examples using the supported environment. Keep instructor notes and lab solutions private.

Build a README with a concept index and a symptom index. Link devShell to shell sessions and PATH. Show how to compare command lookup inside and outside the shell. Add an entry for `Permission denied (publickey)` leading to a safe diagnostic check. Verify commands, links, assets and headings. Document how contributors preserve existing URLs when reorganizing content.

## 2. Pin the instructor checkout

Add the public HTTPS repository at `wiki/` in the course root. Document how to initialize only this submodule, propose edits in the wiki repository, then advance the course pin after review. Check that a fresh checkout resolves the recorded revision without private credentials and that an earlier course revision still resolves its original wiki commit after an update.

## 3. Link and test the student experience

Update `design/delivery/reference.md` and the release checklist in `design/delivery/lab-lifecycle.md`. Replace the proposed routine snapshot export with direct links to stable sections on the public default branch. The instructor pin records what was reviewed. Student links follow subsequent corrections. Keep exact setup commands, expected output, essential recovery steps and paths in each lab.

Use a representative lab guide to test links on GitHub and from an ordinary clone before running setup. Verify a correction is visible through an unchanged lab link. Check links from released guides when renaming pages or headings.

Ask a novice to open the devShell explanation, follow a related concept and return to the same step, then find SSH help using only the error text. Record lost positions, search time and requests for help. If connectivity or navigation prevents use, compare a pinned Markdown export with the same tasks before deciding whether to ship local copies. Defer export automation until that need is demonstrated.
