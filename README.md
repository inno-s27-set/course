# \[S27\] SET

## Syllabus

See [`syllabus.md`](./syllabus.md)

## Lectures

Lecture sources live in the private [`inno-s27-set/lectures`](https://github.com/inno-s27-set/lectures) repository, pinned here at `lectures/` in the same way as the private labs.
Instructors, who always have access to it, check out the pin with `git submodule update --init --checkout -- lectures` before validating weekly plans or building a deck.
A regular clone skips it, so no instructor credentials are needed to read this repository.
Lectures are released steadily: each week, only that lecture's student PDF (without instructor notes) is published as a `lecture-NN/v1` release of this repository.
See [CDR:private_lectures_repository](design/course-decisions/cdr/private_lectures_repository.md).

## Labs

Students fork the published repository for each lab and start with its README.
Instructors can follow the [lab authoring guide](design/labs/README.md).

## Formatting

Organisation Markdown formatting is shared from this repo's root flake.
Consumer repos import its treefmt module (`flakeModules.default`) and pin it in their `flake.lock`.
The pipeline is ESLint sentences-per-line, then Prettier, then ESLint again.
Run `nix fmt` in a consumer repo to format.
Run `nix develop` first if you want VS Code diagnostics and format-on-save.
The devShell `shellHook` is the same one-liner in every consumer repo because the script itself lives here as the shared `md-shell-hook` package (`inno-md-format-shell-hook`), referenced as `shellHook = "${config.packages.md-shell-hook}/bin/inno-md-format-shell-hook";`.
Each consumer only checks in the small companions the hook symlinks into: `.vscode/eslint/package.json` and `.gitignore`, the `eslint.nodePath` and `eslint.options.overrideConfigFile` settings, and the root `eslint.config.mjs` and `prettier.config.mjs` shims.
See `nix/modules/md-format.nix` for the options.
