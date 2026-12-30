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
  # The formatting implementation lives under nix/modules/:
  # md-format.nix is the reusable module re-exported below (its header
  # documents the options), course-format.nix is course-local
  # dogfooding only, and nix/md-tools/ holds the pinned tools.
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
        (import ./nix/modules/md-format.nix inputs)
        (import ./nix/modules/course-format.nix inputs)
      ];

      # Reusable module for consumer flakes (see ./nix/modules/md-format.nix).
      flake.flakeModules.default = import ./nix/modules/md-format.nix inputs;

      # The devShell stays here in flake.nix (course-local, like the
      # extra formatters in nix/modules/course-format.nix); consumers
      # define their own and only reuse the md-shell-hook script.
      # It carries the treefmt wrapper (for `nix fmt` parity and the
      # vscode-treefmt-nix editor extension, which expects a
      # `treefmt` binary on PATH), the pinned tools themselves
      # (for linting without rewriting), and a local editor
      # package in .vscode/eslint whose config/node_modules
      # symlinks the shared md-shell-hook maintains (defined once
      # in nix/modules/md-format.nix, identical in every consumer
      # repo), so the VS Code ESLint extension (eslint.nodePath +
      # overrideConfigFile, see .vscode/settings.json) finds the
      # same pinned ESLint/plugin for diagnostics. Keeping the
      # symlinks in .vscode/eslint instead of a root node_modules
      # leaves the root free for a real pnpm-managed node_modules.
      # The symlinks are gitignored and only ever replaced when
      # they are already symlinks.
      perSystem =
        { config, pkgs, ... }:
        {
          devShells.default = pkgs.mkShellNoCC {
            packages = [
              config.treefmt.build.wrapper
              config.packages.md-tools
              config.packages.md-lint
              config.packages.md-shell-hook
              pkgs.nodejs_26
              pkgs.python313
              pkgs.nickel
              pkgs.uv
            ];
            # Identical in every consumer repo; the script itself is
            # the md-shell-hook package from the shared module.
            shellHook = "${config.packages.md-shell-hook}/bin/inno-md-format-shell-hook";
          };
        };
    };
}
