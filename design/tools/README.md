# Tools

Use this inventory to choose tools for exercises and plan what staff supply.
See [planned tool exposure](../curriculum/tools.md) across all weeks.
All records are proposals. A listing adds no exam requirement.
The [operations](../operations/README.md) describe what students do. A lab can select one of several tools for the same action.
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

Set up direnv and its shell hook on the host. Verify the project environment in a fresh terminal before installing dependencies.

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

- [TOOL-032 · FastAPI](tool/TOOL-032.md) is the backend framework.
- [TOOL-033 · PostgreSQL](tool/TOOL-033.md) is the database management system (DBMS). Students can connect through the [psql CLI](tool/TOOL-001.md).

<!-- End tools -->

## Names students may encounter

Staff can introduce these names where they appear. Students need no separate installation or administration exercise for them.

| Name | Where it appears |
| --- | --- |
| Uvicorn | The [debug launch configuration](../topics/backend.md#proposed-local-workflow) starts this server to receive HTTP requests for the Python application. |
| Caddy | The [reverse proxy](../topics/networking.md) routes a request from a published port to the application. |
| OpenTelemetry | Staff set up [instrumentation](../topics/observability.md). Students may see its name when following a request across trace spans. |
| NixOS | The [staging VM](../delivery/lab-lifecycle.md) runs this operating system. |
| WSL | Some Windows users run the [development environment](../delivery/lab-lifecycle.md) in a Linux distribution through WSL. |
| Node.js and React | In a React frontend, students may see Node.js in build output and React in [browser](../topics/browser.md) errors. |
| Selenium WebDriver | An alternative example of [browser automation](../topics/browser.md). Use one browser runner in practice. |

## Adding a record

Use the name students encounter in the lab.
Add a record when a lab identifies a stack component or students operate a tool directly.
Record its [stable key](../helpers/README.md#shared-nickel-registry) and technology kind in the [Nickel source](tool/TOOL-001.ncl).
Reuse the same ID in both roles. Listing a stack component alone implies no student practice or teaching coverage.
For direct use, describe the prepared environment, describe the [actions](../operations/README.md) it supports and give a concrete example.
For example, psql executes SQL queries and the Python interpreter runs Python programs.
Keep languages and formats such as SQL, Python, Bash syntax and YAML in the relevant topic guides.

Copy an existing `tool/TOOL-NNN.ncl` record and assign the next unused number above the highest issued ID.
Keep IDs stable and never reuse retired numbers.
[Regenerate the pages and this index](../helpers/README.md#edit-a-tool) and select the tool in each relevant activity’s operations.
