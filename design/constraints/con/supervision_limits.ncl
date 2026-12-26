{
  id = "CON:supervision_limits",
  key = "supervision_limits",
  title = "Limits of supervision on personal laptops",
  topic = "Environment and assessment",
  status = "active",
  origin = "derived",
  body = m%"
    Given [personal laptops](personal_laptops.md) and [possible undisclosed help](../../assumptions/asm/undisclosed_help.md), supervision and a submission timestamp cannot establish what help a student used.
    This limits [what a submission can prove](individual_authorship.md).
  "%,
} | (import "../constraint.ncl")
