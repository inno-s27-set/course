import mdFormat from "inno-md-format/eslint";

// Editor diagnostics via the devShell node_modules symlink (see
// flake.nix). CLI/treefmt runs use the generated config from
// nix/md-format-module.nix instead; keep the ignores in sync with
// mdFormat.excludes there.
export default [
  {
    ignores: [
      "**/.scratch/**",
      "**/node_modules/**",
      "lab-vms/**",
      "meetings/**",
      "TODO.md",
      "labs/**",
      "inno-se-toolkit/**",
    ],
  },
  ...mdFormat,
];
