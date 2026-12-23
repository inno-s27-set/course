{
  key = "ssh",
  kind = "CLI",
  status = "proposed",
  title = "SSH",
  group = "lab",
  order = 15,
  setup = m%"
    Staff supply the VM address, username, host fingerprint and key setup instructions.
  "%,
  example = m%"
    [OP-009 · Deploy a revision to staging](../../operations/op/OP-009.md) · [OP-012 · Send an HTTP request](../../operations/op/OP-012.md)

    Connect with the supplied SSH command and check `hostname` before requesting the VM-local URL. Compare with the request from the laptop.
  "%,
}
