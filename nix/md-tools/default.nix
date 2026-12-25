# Hermetic ESLint + Prettier + sentences-per-line derivation.
#
# Called by ../modules/course-format.nix (course's own packages and
# dogfooding) and by ../modules/md-format.nix (consumer flakes),
# always with the same arguments, so every consumer shares one store
# path. Nothing here touches a consumer checkout: dependencies come from the pinned
# pnpm-lock.yaml next to this file via fetchPnpmDeps, and the
# sentences-per-line fork comes from the flake input pinned in
# course's flake.lock.
{
  pkgs,
  sentencesSrc,
}:
let
  # This file lives inside the workspace it builds (nix/md-tools/), so
  # the derivation's own source directory is the workspace root. The
  # assembled source below copies only the named files, never this
  # derivation itself.
  mdToolsSrc = ./.;

  # Assemble the pnpm workspace layout the lockfile expects:
  #   .                                        (nix/md-tools/package.json)
  #   sentences-per-line/packages/...          (flake input checkout)
  # plus the fork's root tsconfigs, which the package tsconfig.build.json
  # files extend via "../../tsconfig.base.build.json".
  assembledSrc = pkgs.runCommand "inno-md-format-src" { } ''
    mkdir -p $out/sentences-per-line/packages
    cp -a ${mdToolsSrc}/package.json \
          ${mdToolsSrc}/pnpm-lock.yaml \
          ${mdToolsSrc}/pnpm-workspace.yaml \
          $out/
    cp -a ${sentencesSrc}/packages/sentences-per-line \
          $out/sentences-per-line/packages/
    cp -a ${sentencesSrc}/packages/eslint-plugin-sentences-per-line \
          $out/sentences-per-line/packages/
    # The package tsconfig.build.json files extend
    # "../../tsconfig.base.build.json", i.e. the fork root, so the
    # tsconfigs belong in sentences-per-line/, not at the workspace root.
    cp -a ${sentencesSrc}/tsconfig.base.json \
          ${sentencesSrc}/tsconfig.base.build.json \
          $out/sentences-per-line/
    chmod -R +w $out
  '';

  # Regenerate after any nix/md-tools/pnpm-lock.yaml change:
  #   nix build .#md-tools-fetcher  (the mismatch error prints the hash)
  pnpmDeps = pkgs.fetchPnpmDeps {
    pname = "inno-md-format";
    version = "0.1.0";
    src = assembledSrc;
    pnpm = pkgs.pnpm;
    fetcherVersion = 5;
    hash = "sha256-Q316Wt7F1678TpWLe1IjGjNEz7NXmFyDiikxdqzs5q8=";
  };
in
pkgs.stdenvNoCC.mkDerivation (finalAttrs: {
  pname = "inno-md-format";
  version = "0.1.0";

  src = assembledSrc;
  inherit pnpmDeps;

  nativeBuildInputs = [
    pkgs.nodejs_26
    pkgs.pnpm
    pkgs.pnpmConfigHook
  ];

  buildPhase = ''
    runHook preBuild
    # Same build lab-vms performed by hand (build:md-tools): the fork
    # packages publish from lib/, which is gitignored upstream.
    ./node_modules/.bin/tsc -b sentences-per-line/packages/sentences-per-line/tsconfig.build.json --force
    ./node_modules/.bin/tsc -b sentences-per-line/packages/eslint-plugin-sentences-per-line/tsconfig.build.json --force
    runHook postBuild
  '';

  installPhase = ''
    runHook preInstall
    mkdir -p $out/bin $out/config $out/node_modules/inno-md-format

    # Mirror the workspace root at $out so pnpm's relative workspace
    # symlinks (node_modules/eslint-plugin-sentences-per-line ->
    # ../sentences-per-line/packages/...) keep resolving in the store.
    cp -a node_modules/. $out/node_modules/
    cp -a sentences-per-line $out/sentences-per-line

    # Shared configs. The treefmt wrapper points ESLint/Prettier at
    # these via --config; the editor package below re-exports them.
    cp -a ${mdToolsSrc}/eslint.config.mjs $out/config/
    cp -a ${mdToolsSrc}/prettier.config.mjs $out/config/

    # Virtual package so a consumer eslint.config.mjs can do
    #   import mdFormat from "inno-md-format/eslint";
    # resolved through the devShell node_modules symlink (see
    # modules/md-format.nix). Bare imports inside the copied configs
    # resolve against $out/node_modules, their ancestor.
    cp -a $out/config/eslint.config.mjs $out/node_modules/inno-md-format/eslint.config.mjs
    cp -a $out/config/prettier.config.mjs $out/node_modules/inno-md-format/prettier.config.mjs
    cat > $out/node_modules/inno-md-format/package.json <<'JSON'
    {
      "name": "inno-md-format",
      "version": "0.1.0",
      "private": true,
      "type": "module",
      "exports": {
        "./eslint": "./eslint.config.mjs",
        "./prettier": "./prettier.config.mjs",
        "./package.json": "./package.json"
      }
    }
    JSON

    # Binaries are thin Node launchers over the pinned installs, so
    # treefmt, the devShell and CI all run identical tool versions.
    cat > $out/bin/eslint <<EOF
    #!/bin/sh
    exec ${pkgs.nodejs_26}/bin/node $out/node_modules/eslint/bin/eslint.js "\$@"
    EOF
    cat > $out/bin/prettier <<EOF
    #!/bin/sh
    exec ${pkgs.nodejs_26}/bin/node $out/node_modules/prettier/bin/prettier.cjs "\$@"
    EOF
    chmod +x $out/bin/eslint $out/bin/prettier

    runHook postInstall
  '';

  # fetchPnpmDeps' own derivation is the reproducible hash target;
  # exposing it lets maintainers regenerate the hash above.
  passthru.fetcher = pnpmDeps;

  meta = {
    description = "Pinned ESLint, Prettier and sentences-per-line fork for inno-s27-set Markdown formatting";
    mainProgram = "eslint";
  };
})
