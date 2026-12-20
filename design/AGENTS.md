# Editing course design

Use the [design index](README.md) to find existing material. Keep the index current when adding or moving guides.
Use the [competency handoff](design-handoff.md) for curriculum priorities and the [earlier handoff](handoff.md) for open assessment questions.

## Where to add material

- Keep target competencies in `competencies/cmp/CMP-NNN.md` and update the [index](competencies/README.md) when adding a record or changing its title or status.
- Put teaching plans, outcomes and Software Project evidence in `curriculum/`. Keep grading rules and the individual exam in `assessment/`.
- Put lab operations and environment requirements in `delivery/`, engineering explanations and worked examples in `topics/`, and pilot data and workload studies in `pilots/weekN/`.
- Follow the [decision guide](course-decisions/README.md) for course decisions and product ADR ownership.
- Keep student tool records in `tools/tool/TOOL-NNN.md` and update the [tool index](tools/README.md).
- Keep shared renderers, templates and tests in `helpers/`. See the [helpers guide](helpers/README.md) for evidence classifications, catalogue review and workload simulation.

## Edit the sources

Edit authored Markdown directly. The four reviews below are generated. Regenerate and commit every changed output alongside its inputs.

| Renderer | Editable inputs relative to this directory | Generated outputs |
| --- | --- | --- |
| `render_scope.py` | `curriculum/scope.toml`, `curriculum/scope-intro.template.md`, `pilots/week7/week7.toml`, linked OP, TOOL and CMP titles | `curriculum/scope.md`, `pilots/week7/week7.md` |
| `render_tools.py` | `curriculum/scope.toml`, `pilots/week7/week7.toml`, `curriculum/competencies.toml`, OP tool links and TOOL records | `curriculum/tools.md` |
| `render_competencies.py` | `curriculum/scope.toml`, `pilots/week7/week7.toml`, `curriculum/competencies.toml`, `helpers/review.template.html` | `curriculum/competencies.html` |

Keep problem keys stable when weeks move. Each key in `scope.toml` needs a matching target in `competencies.toml`, such as `[count]` and `[targets.count]`.
In both the weekly schedule and pilot outcome list, `requires` may reference only earlier entries. Schedule prerequisite activities first.

Give each pilot outcome, activity and check a unique ID. Reference outcome IDs from activities and checks, and classify each check by ID in `competencies.toml`.
Use `extra_competencies` for additional skills practised without adding prerequisites.
Count each activity's minutes once and keep pilot totals aligned with the weekly schedule.

When [passing rules](assessment/assessment.md#passing-criteria), the [exam](assessment/exam.md) or [TA grading guide](assessment/grading.md) change, review the evidence mappings, gap explanations, HTML template and test expectations together.

## Validate from the repository root

Use Python 3.11 or later. Run all renderers after changing shared inputs. Review the generated diffs, then run the drift checks and tests.

```sh
python3 -B design/helpers/render_scope.py
python3 -B design/helpers/render_competencies.py
python3 -B design/helpers/render_tools.py
python3 -B design/helpers/render_scope.py --check
python3 -B design/helpers/render_competencies.py --check
python3 -B design/helpers/render_tools.py --check
python3 -B design/helpers/test_competencies.py
python3 -B design/helpers/test_tools.py
```

After a move, search the repository for the old path and filename. Check incoming links and resolve outgoing links and heading anchors from each document's new location, including generated Markdown and HTML.
In `scope.toml`, write `notes` relative to `curriculum/scope.md` and omit the `.md` suffix.
Resolve links embedded in pilot data or renderer text relative to `pilots/week7/week7.md`. Fix links at the source and regenerate.
