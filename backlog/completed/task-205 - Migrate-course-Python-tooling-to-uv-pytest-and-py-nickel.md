---
id: TASK-205
title: Migrate course Python tooling to uv, pytest and py-nickel
status: Done
assignee: []
created_date: '2026-12-25T20:37:49Z'
updated_date: '2026-12-25T20:48:40Z'
labels: []
dependencies: []
modified_files:
  - pyproject.toml
  - uv.lock
  - .python-version
  - .gitignore
  - flake.nix
  - .vscode/settings.json
  - design/helpers/plans.py
  - wiki/build.py
  - design/helpers/render_registry.py
  - design/helpers/test_registry.py
  - wiki/test_build.py
  - design/helpers/render_competencies.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/AGENTS.md
  - design/helpers/README.md
  - design/handoff.md
  - design/labs/README.md
  - design/labs/lifecycle.md
  - design/studies/ta-workload/README.md
  - wiki/CONTRIBUTING.md
  - assessment/README.md
ordinal: 151000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course tooling currently relies on the Nix-provided python3 and nickel CLI subprocess calls. Adopt uv as the Python toolchain (pinned interpreter, lockfile, pytest) and py-nickel for Nickel evaluation so tooling runs without the Nix Python and without shelling out to the nickel binary. Student lab backends are out of scope.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Root pyproject.toml pins Python 3.13 and declares py-nickel and pytest; uv.lock is generated and .venv is gitignored
- [x] #2 No course tooling Python module invokes the nickel CLI via subprocess; evaluation uses py-nickel with ANSI codes stripped from errors
- [x] #3 uv run pytest passes for design/helpers and wiki tests
- [x] #4 Renderer --check commands pass under the uv environment with no generated drift
- [x] #5 Nix devShell no longer provides python3 (uv instead) and docs use uv run commands
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Add root pyproject.toml (Python 3.13, py-nickel, pytest dev dep, pytest pythonpath/testpaths), .python-version, uv.lock; gitignore .venv
2. Replace nickel CLI subprocess in plans.py, wiki/build.py, render_registry.py, test_registry.py, wiki/test_build.py with py-nickel; strip ANSI from NickelException
3. Update flake.nix (drop pkgs.python3, add pkgs.uv, keep pkgs.nickel for shell) and .vscode interpreter
4. Update documented commands to uv run in design/AGENTS.md, design/helpers/README.md, assessment/README.md, wiki docs
5. Verify uv run pytest and renderer --check commands
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Implemented: root pyproject.toml/.python-version (Python >=3.13,<3.14 because py-nickel 1.19.0 wheels end at cp313), uv.lock (py-nickel 1.19.0, pytest 9.2.0), .venv gitignored. Replaced nickel CLI subprocess with py-nickel in plans.export_nickel, wiki/build.nickel, render_registry.outcome_bindings, test_registry.export (delegates to export_nickel), wiki/test_build contract tests. Key finding: py-nickel searches process cwd before import_paths and before same-directory imports, unlike CLI subprocess cwd=root; export_nickel/wiki nickel/render_registry now chdir to the target directory (restoring cwd) to preserve resolution. NickelException ANSI codes stripped. flake.nix devShell swaps pkgs.python3 for pkgs.uv (pkgs.nickel kept for shell/ad-hoc CLI). Docs updated to uv run / uv run pytest.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated course Python tooling to uv (Python 3.13, pyproject.toml + uv.lock, pytest configured via testpaths/pythonpath) and py-nickel 1.19.0 replacing all nickel CLI subprocess calls; ANSI-stripped errors preserve existing messages/exit behavior; cwd handling mirrors the former subprocess cwd. Evidence: uv run pytest 162 passed + 137 subtests; wiki/build.py --check, plans.py (11 plans), all 10 renderer --check commands and lab README checks pass with no drift; treefmt 0 changed on edited files; nix eval of devShell succeeds. Limitations: devShell evaluated but not fully built; assessment/quizzes/render.py --check fails pre-existing on missing design/curriculum/competencies.toml (deleted in 0568e1c; submodule still references it) although all 9 quiz Nickel exports succeed via py-nickel; assessment/README.md change lives in the assessment submodule.
<!-- SECTION:FINAL_SUMMARY:END -->
