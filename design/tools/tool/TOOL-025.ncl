{
  key = "pnpm",
  kind = "package_manager",
  status = "proposed",
  title = "pnpm",
  group = "environment",
  order = 5,
  setup = m%"
    For labs with a frontend checkout, staff supply pnpm in the development shell and a lockfile.
  "%,
  example = m%"
    [OP-011 · Activate the project environment](../../operations/op/OP-011.md)

    In the supplied frontend directory, run `pnpm install --frozen-lockfile` and check the exit status before launching the frontend.
  "%,
}
