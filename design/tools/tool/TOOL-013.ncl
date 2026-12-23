{
  key = "nix",
  kind = "package_manager",
  status = "proposed",
  title = "Nix",
  group = "environment",
  order = 2,
  setup = "Staff provide platform instructions and a flake with a development shell.",
  example = m%"
    [OP-011 · Activate the project environment](../../operations/op/OP-011.md)

    Compare `command -v uv` before and after `nix develop`. Check the version inside the shell.
  "%,
}
