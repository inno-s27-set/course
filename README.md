# Software Engineering Toolkit (SET) · Spring 2027

In SET you investigate how a software system works, compare repairs and justify engineering decisions.
You’ll use these skills when your Software Project team delivers a product to a customer.

- **Students** — Open the [student handbook](students/README.md) for setup, weekly work, help, submission and assessment.
- **Instructors** — [Prepare a session](#prepare-a-session) or [update teaching materials](#update-teaching-materials).

## Prepare a session

Start with the [weekly teaching plans](design/plans/README.md) to prepare a lecture or lab.

1. Open the week’s **PLAN** link for the learning objectives and sequence of activities.
2. Follow **Brief** in the same row for exercises, setup and assessment requirements.
3. Check [weekly readiness](design/views/readiness.md) and the [validation questions](design/checks.md).

Use the [instructor reviews](design/views/README.md) to investigate gaps across weeks.
Compare [curriculum intent](design/curriculum/README.md) with [assessment policy](design/assessment/assessment.md).
Share [quiz revision](students/revision.md) with students.

For background, see the [syllabus](syllabus.md), [course design](design/README.md) and [target competencies](design/competencies/README.md).

## Share materials with students

- **Lectures** — Publish the week’s slides without instructor notes as `lecture-NN.pdf` on Moodle.
  The slides are in the [`lectures`](./lectures/README.md) submodule.
- **Labs** — Share the published lab repository and ask students to fork it and follow its README.
  Students don’t need access to the private [`labs`](./labs) submodule.
- **Lab support** — Point students to the [student reference](wiki/README.md) to look up errors, [start a development shell](wiki/devshell.md) or [connect to a lab VM](wiki/ssh.md).

## Update teaching materials

See [how to maintain the student handbook](design/helpers/README.md#maintain-the-student-handbook) when moving instructions out of course design.
Use the [teaching plan editing guide](design/helpers/README.md#edit-a-teaching-plan) and [lab authoring guide](design/labs/README.md) to find the source files for generated pages.

Before validating weekly plans or building slides, check out the pinned revision of the private [lectures repository](https://github.com/inno-s27-set/lectures).

```sh
git submodule update --init --checkout -- lectures
```

## Formatting

The formatter runs ESLint to put each sentence on its own line, then Prettier, then ESLint again.

Run `nix fmt` from the repository root to format the course and any initialized `assessment`, `labs`, and `lectures` submodules.
To format only Markdown and Nickel, run `nix fmt -- --formatters=markdown,nickel`.

For VS Code diagnostics and format-on-save:

- [install `direnv`](https://direnv.net/docs/installation.html)
- install `mkhl.direnv` and `vancoding.vscode-treefmt-nix` extension in VS Code
- run `direnv allow` in the course repository root
- run the `direnv: Reset and reload environment` command in VS Code
- run `nix develop` in the course repository root

<details>
<summary>Share the formatter with another course repository</summary>

Import this flake’s treefmt module (`flakeModules.default`) and pin it in the consuming repository’s `flake.lock`.
See the [Markdown module](nix/modules/md-format.nix) for options.

Use the shared hook in the development shell.

```nix
shellHook = "${config.packages.md-shell-hook}/bin/inno-md-format-shell-hook";
```

Commit the files and settings that support the hook in the consuming repository.

- `.vscode/eslint/package.json` and `.gitignore`
- VS Code settings for `eslint.nodePath` and `eslint.options.overrideConfigFile`
- Root configuration files `eslint.config.mjs` and `prettier.config.mjs`

</details>
