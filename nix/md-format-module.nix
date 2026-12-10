# Reusable treefmt/ESLint/Prettier Markdown module for inno-s27-set repos.
#
# This file is a flake-parts module *factory*: course's flake.nix calls
# it with course's flake inputs (`import ./md-format-module.nix inputs`)
# and re-exports the result as `flakeModules.default`. The closure over
# course's inputs is what lets consumers pin everything (nixpkgs tools,
# the sentences-per-line fork, treefmt-nix itself) from course's
# flake.lock alone — a consumer adds one input:
#
#   inputs.md-format.url = "github:inno-s27-set/course";
#   imports = [ inputs.md-format.flakeModules.default ];
#   mdFormat = {
#     enable = true;
#     excludes = [ "backlog/**" "fixtures/**" ];
#   };
#
# The same derivation (../md-tools/default.nix) backs course's own packages and
# every consumer, so `nix fmt`, `nix flake check`, the devShell and
# VS Code always run identical versions.
#
# Editor diagnostics (the VS Code ESLint extension) need the generated
# config and the pinned node_modules at stable paths inside the consumer
# checkout. That wiring is identical in every consumer repo, so it lives
# here once, as the `md-shell-hook` package (see mdShellHook below). A
# consumer devShell only runs it from its shellHook and keeps the
# checked-in companions (.vscode/eslint/package.json and .gitignore, the
# eslint.nodePath / overrideConfigFile settings in .vscode/settings.json,
# and the root eslint/prettier config shims that re-export through the
# symlinks):
#
#   devShells.default = pkgs.mkShellNoCC {
#     packages = [ config.packages.md-shell-hook ... ];
#     shellHook = "${config.packages.md-shell-hook}/bin/inno-md-format-shell-hook";
#   };
#
# The generated config also remains exposed as the `md-eslint-config`
# package, for consumers that hand-roll their own symlink script instead.
courseInputs:
{ config, lib, ... }:
let
  # Declared `flake = false` in course's flake.nix, so the input is a
  # plain source path; tolerate a flake output shape as well.
  sentencesSrc =
    if builtins.isPath courseInputs.sentences-per-line then
      courseInputs.sentences-per-line
    else
      courseInputs.sentences-per-line.outPath;

  # Scope shared by treefmt's global excludes and the generated ESLint
  # config's ignores. Per-repo additions go in mdFormat.excludes.
  defaultExcludes = [
    ".git/**"
    ".scratch/**"
    "result"
    "**/node_modules/**"
    "**/pnpm-lock.yaml"
    "**/package-lock.json"
    "**/uv.lock"
    # Editor-package symlinks created by md-shell-hook (see below);
    # formatters must not write through them into the Nix store.
    ".vscode/eslint/eslint.config.mjs"
    ".vscode/eslint/prettier.config.mjs"
  ];

  # Same extension list as treefmt-nix's prettier module, minus Markdown
  # (handled by the ESLint pipeline formatter below).
  prettierCodeIncludes = [
    "*.cjs"
    "*.css"
    "*.html"
    "*.js"
    "*.json"
    "*.json5"
    "*.jsx"
    "*.mjs"
    "*.scss"
    "*.ts"
    "*.tsx"
    "*.vue"
    "*.yaml"
    "*.yml"
  ];
in
{
  imports = [ courseInputs.treefmt-nix.flakeModule ];

  options.mdFormat = {
    enable = lib.mkEnableOption "shared Markdown formatting (ESLint sentences-per-line + Prettier via treefmt)";

    excludes = lib.mkOption {
      type = lib.types.listOf lib.types.str;
      default = [ ];
      example = [
        "backlog/**"
        "TODO.md"
        "fixtures/**"
      ];
      description = ''
        Extra paths excluded from formatting and linting, on top of the
        shared defaults (.git/, .scratch/, node_modules/, lockfiles).
        Use for CLI-managed files (e.g. Backlog.md tasks), fixtures and
        shipped code that keeps its own style.
      '';
    };

    extraEslintRules = lib.mkOption {
      type = lib.types.lines;
      default = "";
      description = ''
        JavaScript lines merged into a final
        { files = ["**/*.md"]; rules = { ... } } object in the
        generated ESLint config. Written as JavaScript lines, e.g.:
          "markdown/no-missing-atx-heading-space": "off",
      '';
    };

    prettierCode = lib.mkOption {
      type = lib.types.bool;
      default = true;
      description = ''
        Also format non-Markdown Prettier types (JSON/YAML/JS/TS/CSS…)
        with the same pinned Prettier, as a second treefmt formatter.
        VS Code format-on-save goes through treefmt either way, so
        disabling this makes the editor leave those types alone too.
      '';
    };
  };

  config = lib.mkIf config.mdFormat.enable {
    perSystem =
      { pkgs, ... }:
      let
        cfg = config.mdFormat;
        allExcludes = defaultExcludes ++ cfg.excludes;

        mdTools = import ../md-tools/default.nix {
          inherit pkgs;
          sentencesSrc = sentencesSrc;
        };

        # Per-consumer ESLint config, generated in the store. It must
        # live outside the consumer tree (hence --config): ESLint
        # matches its ignores against the working directory, verified
        # against the pinned tools. The shared config it re-exports
        # resolves its bare imports from mdTools' own node_modules.
        genEslintConfig = pkgs.writeText "inno-md-eslint.config.mjs" ''
          import base from "${mdTools}/config/eslint.config.mjs";

          export default [
            {
              ignores: ${lib.toJSON allExcludes},
            },
            ...base,
          ${lib.optionalString (cfg.extraEslintRules != "") ''
              {
                files: ["**/*.md"],
                rules: {
            ${cfg.extraEslintRules}
                },
              },
          ''}
          ];
        '';

        prettierConfig = "${mdTools}/config/prettier.config.mjs";

        # One formatter, two modes (selected by $1), mirroring lab-vms'
        # original pipeline exactly:
        #   markdown: ESLint --fix, then Prettier, then ESLint check.
        #             The first pass may exit non-zero for problems only
        #             Prettier's rewrapping can settle, hence `|| true`
        #             before the gated final pass. Keeping all three
        #             steps in one formatter makes the order independent
        #             of treefmt's formatter ordering.
        #   prettier: pinned Prettier --write for non-Markdown types.
        # treefmt runs commands from the project root, which is where
        # the optional consumer .prettierignore is picked up.
        formatter = pkgs.writeShellScriptBin "inno-md-format-treefmt" ''
          mode=$1
          shift
          [ "$#" -eq 0 ] && exit 0

          eslint=${mdTools}/bin/eslint
          prettier=${mdTools}/bin/prettier

          prettierIgnoreArgs=()
          if [ -f .prettierignore ]; then
            prettierIgnoreArgs=(--ignore-path .prettierignore)
          fi

          case "$mode" in
            markdown)
              "$eslint" --config ${genEslintConfig} --fix --no-error-on-unmatched-pattern "$@" || true
              "$prettier" --write --config ${prettierConfig} "''${prettierIgnoreArgs[@]}" "$@"
              "$eslint" --config ${genEslintConfig} --max-warnings 0 --no-error-on-unmatched-pattern "$@"
              ;;
            prettier)
              "$prettier" --write --config ${prettierConfig} "''${prettierIgnoreArgs[@]}" "$@"
              ;;
            *)
              echo "inno-md-format: unknown mode '$mode'" >&2
              exit 2
              ;;
          esac
        '';

        # Lint-only entry point for devShells and CI jobs that gate on
        # Markdown without rewriting it. No arguments lints "**/*.md"
        # (ESLint's own glob, respecting the config ignores above).
        mdLint = pkgs.writeShellScriptBin "inno-md-lint" ''
          if [ "$#" -eq 0 ]; then
            set -- "**/*.md"
          fi
          exec ${mdTools}/bin/eslint --config ${genEslintConfig} --max-warnings 0 "$@"
        '';

        # Shared devShell hook: maintain the .vscode/eslint editor
        # package symlinks (generated ESLint config, shared Prettier
        # config, pinned node_modules) so the VS Code ESLint extension
        # (eslint.nodePath + overrideConfigFile, see the consumer's
        # .vscode/settings.json) finds the same pinned tools as
        # `nix fmt`. Defined once here so every consumer devShell runs
        # the identical script (previously copy-pasted per repo, with
        # only the warning prefix differing); consumers only reference
        # it from their shellHook, and usually also put the package on
        # the devShell PATH to re-run it by hand. An existing symlink
        # is repointed when stale; anything else at a target path is
        # left alone with a warning, so a real file a consumer cares
        # about is never clobbered. Optional $1 overrides the
        # editor-package directory (default .vscode/eslint, relative
        # to the working directory, i.e. the repo root in a devShell).
        mdShellHook = pkgs.writeShellScriptBin "inno-md-format-shell-hook" ''
          editor_dir=''${1:-.vscode/eslint}

          link_editor_package_entry() {
            if [ -L "$2" ]; then
              if [ "$(readlink "$2")" != "$1" ]; then
                rm "$2"
                ln -s "$1" "$2"
              fi
            elif [ ! -e "$2" ]; then
              ln -s "$1" "$2"
            else
              echo "inno-md-format devShell: $2 exists and is not a symlink;" >&2
              echo "  leaving it alone (remove it to use the pinned Nix tools)." >&2
            fi
          }

          mkdir -p "$editor_dir"
          link_editor_package_entry ${genEslintConfig} "$editor_dir/eslint.config.mjs"
          link_editor_package_entry ${mdTools}/config/prettier.config.mjs "$editor_dir/prettier.config.mjs"
          link_editor_package_entry ${mdTools}/node_modules "$editor_dir/node_modules"
        '';
      in
      {
        packages = {
          md-format = formatter;
          md-lint = mdLint;
          md-shell-hook = mdShellHook;

          # Generated config as a package: a stable path for a
          # hand-rolled devShell shellHook to symlink into a local
          # editor package (see VS Code's
          # eslint.options.overrideConfigFile), instead of symlinking
          # a whole node_modules at the consumer's repo root. The
          # standard wiring is md-shell-hook above, which symlinks
          # this same generated config.
          md-eslint-config = pkgs.runCommand "inno-md-eslint-config" { } ''
            mkdir -p $out
            cp ${genEslintConfig} $out/eslint.config.mjs
          '';
        };

        treefmt = {
          projectRootFile = "flake.nix";

          # No flakeCheck=false needed: the tools and generated config
          # are store paths, so treefmt's sandbox check can run the
          # pipeline on a copied tree. A failed check means unformatted
          # or unlintable Markdown in the working tree copy.

          settings = {
            global.excludes = allExcludes;

            formatter = {
              markdown = {
                command = "${formatter}/bin/inno-md-format-treefmt";
                options = [ "markdown" ];
                includes = [ "*.md" ];
              };
            }
            // lib.optionalAttrs cfg.prettierCode {
              prettier-code = {
                command = "${formatter}/bin/inno-md-format-treefmt";
                options = [ "prettier" ];
                includes = prettierCodeIncludes;
              };
            };
          };
        };
      };
  };
}
