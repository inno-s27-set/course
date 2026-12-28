# This file is generated. Do not edit it directly.
# Edit wiki/wiki.ncl, design/competencies/cmp/*.ncl or their imports instead.
# Regenerate with render_registry.py.
let wiki = import "../wiki/registry.ncl" in
{
  topics = wiki.topics,
  examples = std.record.map (fun key example => example & { id = "EXAMPLE:%{key}" }) wiki.examples,
  concepts =
    {
      measurement-boundary = wiki.concepts.testing.measurement-boundary,
      test-oracle = wiki.concepts.testing.test-oracle,
    }
    & wiki.concepts.access
    & wiki.concepts."containers/storage"
    & wiki.concepts.database
    & wiki.concepts.devshell
    & wiki.concepts.integration
    & wiki.concepts.networking
    & wiki.concepts.python
    & wiki.concepts.shell,
  principles =
    wiki.principles."containers/storage"
    & wiki.principles.database
    & wiki.principles.networking,
  tools =
    wiki.tools.backend
    & wiki.tools.browser
    & wiki.tools."containers/storage"
    & wiki.tools.database
    & wiki.tools.devshell
    & wiki.tools.integration
    & wiki.tools.networking
    & wiki.tools.observability
    & wiki.tools.python
    & wiki.tools.shell
    & wiki.tools.ssh
    & wiki.tools.testing,
  competencies = {
    communicate-evidence = import "competencies/cmp/communicate-evidence.ncl",
    determine-requirement = import "competencies/cmp/determine-requirement.ncl",
    diagnose-discrepancy = import "competencies/cmp/diagnose-discrepancy.ncl",
    evaluate-check = import "competencies/cmp/evaluate-check.ncl",
    evaluate-repairs = import "competencies/cmp/evaluate-repairs.ncl",
    explain-transformation = import "competencies/cmp/explain-transformation.ncl",
    inspect-stored-state = import "competencies/cmp/inspect-stored-state.ncl",
    interpret-ci-run = import "competencies/cmp/interpret-ci-run.ncl",
    judge-compliance = import "competencies/cmp/judge-compliance.ncl",
    localize-reachability-failure = import "competencies/cmp/localize-reachability-failure.ncl",
    locate-code = import "competencies/cmp/locate-code.ncl",
    prepare-change = import "competencies/cmp/prepare-change.ncl",
    prevent-credential-disclosure = import "competencies/cmp/prevent-credential-disclosure.ncl",
    reconcile-metric = import "competencies/cmp/reconcile-metric.ncl",
    recover-service = import "competencies/cmp/recover-service.ncl",
    reproduce-discrepancy = import "competencies/cmp/reproduce-discrepancy.ncl",
    run-known-revision = import "competencies/cmp/run-known-revision.ncl",
    trace-behavior = import "competencies/cmp/trace-behavior.ncl",
    verify-access-rule = import "competencies/cmp/verify-access-rule.ncl",
    verify-deployment = import "competencies/cmp/verify-deployment.ncl",
  },
}
