{
  id = "CON:staging-vm-resources",
  key = "staging-vm-resources",
  title = "Staging VM resources",
  topic = "Environment and assessment",
  status = "active",
  origin = "given",
  body = m%"
    The [lab environment](../../delivery/lab-lifecycle.md#environment-responsibilities) provides one NixOS staging VM per student with two CPUs and 4 GB RAM.

    See [environment checks](../../course-decisions/cdr/deploy-from-source.md#environment-checks).
  "%,
} | (import "../constraint.ncl")
