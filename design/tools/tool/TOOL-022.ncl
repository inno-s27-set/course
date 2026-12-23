{
  key = "direnv",
  kind = "CLI",
  status = "proposed",
  title = "direnv",
  group = "environment",
  order = 3,
  setup = m%"
    Staff supply installation instructions, a hook for each supported shell and a reviewed `.envrc` that activates the Nix environment.
  "%,
  example = m%"
    [OP-011 · Activate the project environment](../../operations/op/OP-011.md)

    1. Install direnv and enable the hook in the shell startup file.
    2. Open a fresh terminal, enter the checkout and read `.envrc` and the scripts it loads.
    3. Run `direnv allow` only after checking that you trust them.
    4. Verify `command -v uv` and `uv --version` after leaving and re-entering the directory.
    5. Review changes before allowing them again.
  "%,
}
