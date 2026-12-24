# AGENTS.md

## Git

- Review `git status` and the staged diff before committing.
- Use a Conventional Commits subject with an optional scope, such as `docs: clarify lab deadlines` or `feat(syllabus): extend learning objectives`.
- After a blank line, explain what changed and why.
  Include the reasoning behind significant decisions, relevant tradeoffs, and validation results.
- End each Codex-assisted commit message with the following trailers, separated from the body by a blank line.
  Replace the placeholders with the active session's model and reasoning effort.

  ```text
  Harness: Codex
  Model: <model> <reasoning effort>
  ```

<!-- BACKLOG.MD GUIDELINES START -->
<!-- backlog.md-instructions-version: 1.57.4 -->

## Backlog.md

This project tracks work, plans, documents, and decisions with Backlog.md.
Before searching, creating, planning, implementing, or finishing tracked work, run `backlog agent-instructions` and read only the guide for your current step.
Change Backlog records exclusively through the `backlog` CLI (`backlog <command> --help`), not by editing files under `backlog/` directly.
<!-- BACKLOG.MD GUIDELINES END -->
