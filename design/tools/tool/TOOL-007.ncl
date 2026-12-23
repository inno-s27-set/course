{
  key = "git",
  kind = "VCS",
  status = "proposed",
  title = "Git",
  group = "lab",
  order = 10,
  setup = "Staff supply a checkout, a patch and a base revision.",
  example = m%"
    [OP-009 · Deploy a revision to staging](../../operations/op/OP-009.md) · [OP-010 · Apply a supplied patch](../../operations/op/OP-010.md) · [OP-013 · Review a proposed change](../../operations/op/OP-013.md)

    Run `git apply --check fix.patch` before `git apply fix.patch`. Inspect `git diff` and separate the repair from any earlier edits.
  "%,
}
