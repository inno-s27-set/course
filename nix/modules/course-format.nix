# Course-local formatting on top of the shared module in ./md-format.nix.
#
# Dogfoods mdFormat for this repo and adds the course-only pieces:
# packages.md-tools (the pinned tools lab-vms reads from this flake),
# the nixfmt/Nickel formatters, and the `format-course` wrapper the
# course submodule traversal needs. The devShell stays in ../../flake.nix.
# Consumer flakes import only md-format.nix (re-exported as
# flakeModules.default); this factory is wired up solely by
# ../../flake.nix. Like md-format.nix it takes course's flake inputs
# (closure over the sentences-per-line pin).
courseInputs:
{ ... }:
{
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
      # Preserve the exact bytes produced by the explorer build and exporter.
      "design/views/explorer.html"
      "design/helpers/explorer/dataset.ts"
      "design/helpers/explorer/package-lock.json"
      "lab-vms/**"
      "meetings/**"
      "lectures/backlog/**"
      "assessment/backlog/**"
      "TODO.md"
      "labs/backlog/**"
      # The lab renderer checks these pages byte for byte, including GitHub alerts.
      "labs/lab-??/{README,TA}.md"
      "labs/lab-??/lab/exercises/exercise-??/{README,TA}.md"
      "design/helpers/fixtures/lab-??/{README,TA}.md"
      "design/helpers/fixtures/lab-??/lab/exercises/exercise-??/{README,TA}.md"
      "inno-se-toolkit/**"
    ];
  };

  perSystem =
    { config, pkgs, ... }:
    let
      mdTools = import ../md-tools/default.nix {
        inherit pkgs;
        sentencesSrc = courseInputs.sentences-per-line;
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

      # Git traversal stops at submodules. Include initialized submodules in
      # whole-course runs, preserving explicit file and directory arguments.
      treefmt.flakeFormatter = false;
      formatter = pkgs.writeShellApplication {
        name = "format-course";
        runtimeInputs = [ config.treefmt.build.wrapper ];
        text = ''
          for arg in "$@"; do
            case "$arg" in
              --ci|--no-cache|--fail-on-change|-v|-vv|--verbose|-q|--quiet|--formatters=*) ;;
              *) exec treefmt "$@" ;;
            esac
          done
          set -- "$@" .
          for dir in assessment labs lectures; do
            if [[ -e "$dir/.git" ]]; then
              set -- "$@" "$dir"
            fi
          done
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
    };
}
