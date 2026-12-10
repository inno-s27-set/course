# \[S27\] SET

## Syllabus

See [`syllabus.md`](./syllabus.md)

## Lectures

## Formatting

Organisation Markdown formatting is shared from this repo's root flake.
Consumer repos import its treefmt module (`flakeModules.default`) and pin it in their `flake.lock`.
The pipeline is ESLint sentences-per-line, then Prettier, then ESLint again.
Run `nix fmt` in a consumer repo to format.
Run `nix develop` first if you want VS Code diagnostics and format-on-save.
See `nix/md-format-module.nix` for the options.
