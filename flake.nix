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
    # hermetically by ./md-tools/default.nix from this pin. Bump with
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
      # TODO.md, labs/ and inno-se-toolkit/ are untracked local trees
      # that are not part of this repo yet.
      mdFormat = {
        enable = true;
        excludes = [
          "lab-vms/**"
          "meetings/**"
          "TODO.md"
          "labs/**"
          "inno-se-toolkit/**"
        ];
      };

      perSystem =
        { config, pkgs, ... }:
        let
          mdTools = import ./md-tools/default.nix {
            inherit pkgs;
            sentencesSrc = inputs.sentences-per-line;
          };
        in
        {
          packages.md-tools = mdTools;

          # Course-local: also format this flake's own Nix files.
          # Consumers enable their own additional formatters (lab-vms
          # adds ruff/shfmt/taplo) alongside the shared module.
          treefmt.programs.nixfmt.enable = true;

          # treefmt wrapper (for `nix fmt` parity and the
          # vscode-treefmt-nix editor extension, which expects a
          # `treefmt` binary on PATH), the pinned tools themselves
          # (for linting without rewriting), and a node_modules symlink
          # so the VS Code ESLint extension finds the same pinned
          # ESLint/plugin for diagnostics. The symlink is gitignored
          # and only ever replaced when it is already a symlink.
          devShells.default = pkgs.mkShellNoCC {
            packages = [
              config.treefmt.build.wrapper
              mdTools
              config.packages.md-lint
              pkgs.nodejs_26
            ];
            shellHook = ''
              if [ -L node_modules ]; then
                if [ "$(readlink node_modules)" != "${mdTools}/node_modules" ]; then
                  rm node_modules
                  ln -s ${mdTools}/node_modules node_modules
                fi
              elif [ ! -e node_modules ]; then
                ln -s ${mdTools}/node_modules node_modules
              else
                echo "inno-md-format devShell: node_modules exists and is not a symlink;" >&2
                echo "  leaving it alone (remove it to use the pinned Nix tools)." >&2
              fi
            '';
          };
        };
    };
}
