---
id: doc-2
title: Course wiki implementation plan
created_date: '2026-12-21T15:20:19Z'
updated_date: '2026-12-24T14:23:47Z'
---
## Current baseline

TASK-104 established the public student reference in `inno-s27-set/wiki`. The course now tracks the canonical files directly in `wiki/`, replacing the submodule from TASK-105. Keep the concept and symptom indexes, relative links and compatibility guidance in `wiki/CONTRIBUTING.md`. Existing links into the public wiki must continue to resolve.

## Who owns a term?

The wiki owns the identity and meaning of each term. Give every term a stable ID, a readable Nickel key, a kind, a title and a definition. Preserve existing IDs and keys across title changes. Start with concepts, principles and tools. A principle can refer to the concepts it relates. Keep aliases searchable. An error message can lead to a term without becoming a term itself.

Generate Markdown pages and an index from the same Nickel records that supply the registry. Keep longer guides and troubleshooting walkthroughs alongside them. For example, a student searching for `Permission denied (publickey)` should still reach SSH help. Exercise both existing wiki explanations such as PATH and course concepts such as CONCEPT/containers/storage/bind_mount (bind mount). Rewrite links to course-only examples before publishing.

This revises the catalog ownership described in doc-6. Keep `design/registry.ncl` as the interface for course authors. Existing expressions such as `r.concepts.composite_key` must still resolve to CONCEPT/database/composite_key. The course owns competencies, outcomes and evidence of where terms are assumed, introduced, practised or assessed. Use the same IDs to trace coverage. A wiki entry alone provides no teaching evidence. The public wiki must build independently of private materials.

## What ships with a lab?

Commit the complete student-facing wiki as ordinary files in every private `labs/lab-NN/wiki/`. Include generated pages, guides, indexes and assets. Publish that same tree at `wiki/` in each student repository. A relative link from the lab README works in both places. Keep exact commands, expected results and essential recovery steps in the lab.

This replaces the earlier live-link pilot. Copies cost repository space and fixes need an explicit refresh. In return students can search locally before setup, and a released lab retains its reviewed explanations.

## How corrections reach students

1. Review and commit corrections to `wiki/` in the course repository.
2. Run one command against that course revision to refresh every private lab. Record the source revision with each snapshot. Provide a check mode that lists missing, stale or locally changed copies without writing.
3. Review and commit the lab changes together, then update the course labs pin. A second refresh should produce no diff. Reconcile unexpected local edits before replacing them.
4. Publish from the recorded lab revision. Verify the exported wiki matches the reviewed copy. Corrections to released labs require a deliberate new release. Earlier releases remain reproducible.

## Pilot

Use a representative lab on GitHub and in a fresh offline clone. Have a novice follow a devShell link, explore a related term, return to the same step and find SSH help by error text. Record time, lost positions and requests for help. Rehearse a correction across private labs and compare old and new exports.
