{
  description = "Organisation-shared Markdown formatting (ESLint sentences-per-line + Prettier) and course formatting";

  # This is the shared flake other inno-s27-set repos consume. It pins
  # nixpkgs centrally (the same nixos-26.11 branch/revision the lab VMs
  # use, see lab-vms/vms/flake.nix) plus the sentences-per-line fork, so
  # a consumer only adds this one input and pins it in its flake.lock:
  #
  #   inputs.md-format.url = "github:inno-s27-set/course";
  #   imports = [ inputs.md-format.flakeModules.default ];
  #   mdFormat.enable = true;
  #   devShells.default.shellHook =
  #     "${config.packages.md-shell-hook}/bin/inno-md-format-shell-hook";
  #
  # The course repo dogfoods the module below for its own docs.
  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-26.11";
    flake-parts = {
      url = "github:hercules-ci/flake-parts";
      inputs.nixpkgs-lib.follows = "nixpkgs";
    };
    treefmt-nix = {
      url = "github:numtide/treefmt-nix";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    # The ESLint plugin is a local fork (list/blockquote prefix fixes,
    # no-split-sentence) that is not published to npm; it is built
    # hermetically by ./nix/md-tools/default.nix from this pin. Bump with
    # `nix flake update sentences-per-line` in this repo. The fork repo
    # has no flake.nix of its own, hence `flake = false`: the input is
    # a plain source tree, and this flake's lock pins its revision.
    sentences-per-line = {
      url = "github:inno-s27-set/sentences-per-line";
      flake = false;
    };
  };

  outputs =
    inputs@{ flake-parts, ... }:
    flake-parts.lib.mkFlake { inherit inputs; } {
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
      ];

      imports = [
        inputs.treefmt-nix.flakeModule
        (import ./nix/md-format-module.nix inputs)
      ];

      # Reusable module for consumer flakes (see ./nix/md-format-module.nix).
      flake.flakeModules.default = import ./nix/md-format-module.nix inputs;

      # Dogfood: format course's own Markdown with the shared pipeline.
      # lab-vms/ and meetings/ are submodules with their own formatting.
      # TODO.md and inno-se-toolkit/ are untracked local trees
      # that are not part of this repo yet. The .vscode/eslint symlinks
      # the shared shellHook maintains are excluded by the module's
      # defaults, not here.
      mdFormat = {
        enable = true;
        excludes = [
          "backlog/**"
          "lab-vms/**"
          "meetings/**"
          "lectures/**"
          "private/**"
          "TODO.md"
          "labs/backlog/**"
          "inno-se-toolkit/**"
        ];
      };

      perSystem =
        { config, pkgs, ... }:
        let
          mdTools = import ./nix/md-tools/default.nix {
            inherit pkgs;
            sentencesSrc = inputs.sentences-per-line;
          };
        in
        {
          packages.md-tools = mdTools;

          # Course-local: also format Nix and Nickel files.
          # Consumers enable their own additional formatters (lab-vms
          # adds ruff/shfmt/taplo) alongside the shared module.
          treefmt.programs.nixfmt.enable = true;
          # Keep the lab applications out of the course code formatters.
          treefmt.settings.formatter.nixfmt.excludes = [ "labs/**" ];
          treefmt.settings.formatter.prettier-code.excludes = [ "labs/**" ];

          # Git traversal stops at submodules. Give treefmt both roots for
          # whole-course runs, preserving explicit file and directory arguments.
          treefmt.flakeFormatter = false;
          formatter = pkgs.writeShellApplication {
            name = "format-course";
            runtimeInputs = [ config.treefmt.build.wrapper ];
            text = ''
              if [[ -e labs/.git ]]; then
                for arg in "$@"; do
                  case "$arg" in
                    --ci|--no-cache|--fail-on-change|-v|-vv|--verbose|-q|--quiet) ;;
                    *) exec treefmt "$@" ;;
                  esac
                done
                set -- "$@" . labs
              fi
              exec treefmt "$@"
            '';
          };

          # Nickel rewrites even clean files, which treefmt counts as changes.
          treefmt.settings.formatter.nickel = {
            includes = [
              "*.ncl"
              "*.nickel"
            ];
            command = pkgs.writeShellApplication {
              name = "format-nickel";
              runtimeInputs = [ pkgs.nickel ];
              text = ''
                for file in "$@"; do
                  nickel format --check -- "$file" 2>/dev/null || nickel format -- "$file"
                done
              '';
            };
          };

          # treefmt wrapper (for `nix fmt` parity and the
          # vscode-treefmt-nix editor extension, which expects a
          # `treefmt` binary on PATH), the pinned tools themselves
          # (for linting without rewriting), and a local editor
          # package in .vscode/eslint whose config/node_modules
          # symlinks the shared md-shell-hook maintains (defined once
          # in nix/md-format-module.nix, identical in every consumer
          # repo), so the VS Code ESLint extension (eslint.nodePath +
          # overrideConfigFile, see .vscode/settings.json) finds the
          # same pinned ESLint/plugin for diagnostics. Keeping the
          # symlinks in .vscode/eslint instead of a root node_modules
          # leaves the root free for a real pnpm-managed node_modules.
          # The symlinks are gitignored and only ever replaced when
          # they are already symlinks.
          devShells.default = pkgs.mkShellNoCC {
            packages = [
              config.treefmt.build.wrapper
              mdTools
              config.packages.md-lint
              config.packages.md-shell-hook
              pkgs.nodejs_26
              pkgs.nickel
              pkgs.python3
            ];
            # Identical in every consumer repo; the script itself is
            # the md-shell-hook package from the shared module.
            shellHook = "${config.packages.md-shell-hook}/bin/inno-md-format-shell-hook";
          };
        };
    };
}
