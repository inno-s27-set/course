# Tools

Use this inventory to understand what each tool does and choose tools for exercises.
See [planned tool exposure](../curriculum/tools.md) across all weeks.
All records are proposals. A listing adds no exam requirement.
The [operations](../helpers/README.md#activity-operations) describe what students do. A lab can select one of several tools for the same action.
The [design helpers](../helpers/README.md) maintain course materials.

## Proposed records

<!-- Tools -->

### Lab work

Students use these interfaces to inspect evidence, change code or check a result.

- [TOOL-006 · Browser](tool/TOOL-006.md)
- [TOOL-023 · Browser DevTools](tool/TOOL-023.md)
- [TOOL-009 · VS Code](tool/TOOL-009.md)
- [TOOL-003 · Python debugger](tool/TOOL-003.md)
- [TOOL-024 · Python interpreter](tool/TOOL-024.md)
- [TOOL-010 · pytest](tool/TOOL-010.md)
- [TOOL-001 · psql](tool/TOOL-001.md)
- [TOOL-005 · pgAdmin](tool/TOOL-005.md)
- [TOOL-004 · OpenObserve](tool/TOOL-004.md)
- [TOOL-007 · Git](tool/TOOL-007.md)
- [TOOL-008 · GitHub](tool/TOOL-008.md)
- [TOOL-015 · GitHub Actions](tool/TOOL-015.md)
- [TOOL-011 · Docker](tool/TOOL-011.md)
- [TOOL-012 · Docker Compose](tool/TOOL-012.md)
- [TOOL-014 · SSH](tool/TOOL-014.md)
- [TOOL-016 · curl](tool/TOOL-016.md)
- [TOOL-017 · Swagger UI](tool/TOOL-017.md)

### Environment setup

These tools manage development environments and project dependencies.

- [TOOL-028 · Terminal and shell](tool/TOOL-028.md)
- [TOOL-013 · Nix](tool/TOOL-013.md)
- [TOOL-022 · direnv](tool/TOOL-022.md)
- [TOOL-002 · uv](tool/TOOL-002.md)
- [TOOL-025 · pnpm](tool/TOOL-025.md)

### Supplied commands

Students follow the lab instructions and check the result. Staff maintain the tasks and scripts.

- [TOOL-026 · Poe the Poet (poe)](tool/TOOL-026.md)
- [TOOL-027 · Course script (./lab)](tool/TOOL-027.md)

### Candidates for particular exercises

Prefer Playwright for the browser exercise. Choose a type checker when preparing the Python checks. Keep the other options here until the exercises settle.

- [TOOL-020 · Playwright](tool/TOOL-020.md)
- [TOOL-018 · Ruff](tool/TOOL-018.md)
- [TOOL-019 · Pyright](tool/TOOL-019.md)
- [TOOL-031 · ty](tool/TOOL-031.md)
- [TOOL-021 · ripgrep](tool/TOOL-021.md)
- [TOOL-029 · jq](tool/TOOL-029.md)
- [TOOL-030 · GitLens](tool/TOOL-030.md)

### Application stack

- [TOOL-032 · FastAPI](tool/TOOL-032.md)
- [TOOL-033 · PostgreSQL](tool/TOOL-033.md)

<!-- End tools -->

## Names students may encounter

Staff can introduce these names where they appear. Students need no separate installation or administration exercise for them.

| Name | Where it appears |
| --- | --- |
| Uvicorn | The [debug launch configuration](../plans/backend.md#proposed-local-workflow) starts this server to receive HTTP requests for the Python application. |
| Caddy | The [reverse proxy](../plans/networking.md) routes a request from a published port to the application. |
| OpenTelemetry | Staff set up [instrumentation](../plans/observability.md). Students may see its name when following a request across trace spans. |
| NixOS | The [staging VM](../delivery/lab-lifecycle.md) runs this operating system. |
| WSL | Some Windows users run the [development environment](../delivery/lab-lifecycle.md) in a Linux distribution through WSL. |
| Node.js and React | In a React frontend, students may see Node.js in build output and React in [browser](../plans/browser.md) errors. |
| Selenium WebDriver | An alternative example of [browser automation](../plans/browser.md). Use one browser runner in practice. |

## Adding a record

Use the name students encounter in the lab.
Add a record when a lab identifies a stack component or students operate a tool directly.
Record its [stable key](../helpers/README.md#shared-nickel-registry) and technology kind in the [Nickel source](tool/TOOL-001.ncl).
Reuse the same ID in both roles. Listing a stack component alone implies no student practice or teaching coverage.
Use `description` to define what the tool is and what it does. Keep setup instructions in the [lab guide](../delivery/lab-lifecycle.md).
Link to the tool from the [operations](../helpers/README.md#activity-operations) that use it.
Keep languages and formats such as SQL, Python, Bash syntax and YAML in the relevant [wiki articles](../../wiki/README.md#topics).

Copy an existing `tool/TOOL-NNN.ncl` record and assign the next unused number above the highest issued ID.
Keep IDs stable and never reuse retired numbers.
[Regenerate the pages and this index](../helpers/README.md#edit-a-tool) and select the tool in each relevant activity’s operations.
