{
  id = "CON:deployment_access",
  key = "deployment_access",
  title = "Deployment access",
  topic = "Environment and assessment",
  status = "active",
  origin = "given",
  body = m%"
    SET has no production environment.
    GitHub-hosted runners cannot reliably reach staging VMs inside the university network.

    See [deployment from source](../../course-decisions/cdr/deploy_from_source.md).
  "%,
} | (import "../constraint.ncl")
